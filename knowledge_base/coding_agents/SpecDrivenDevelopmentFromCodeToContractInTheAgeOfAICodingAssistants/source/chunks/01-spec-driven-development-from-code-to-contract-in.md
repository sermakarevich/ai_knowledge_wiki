# Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants

# Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants

Deepak Babu Piskala

Seattle, USA
Technical Report

_**Abstract**_ **—The** **rise** **of** **AI** **coding** **assistants** **has** **reignited** **in-**
**terest** **in** **an** **old** **idea:** **what** **if** **specifications—not** **code—were**
**the** **primary** **artifact** **of** **software** **development?** **Spec-driven** **de-**
**velopment** **(SDD)** **inverts** **the** **traditional** **workflow** **by** **treating**
**specifications** **as** **the** **source** **of** **truth** **and** **code** **as** **a** **generated**
**or** **verified** **secondary** **artifact.** **This** **paper** **provides** **practitioners**
**with** **a** **comprehensive** **guide** **to** **SDD,** **covering** **its** **principles,**
**workflow** **patterns,** **and** **supporting** **tools.** **We** **present** **three** **levels**
**of** **specification** **rigor—spec-first,** **spec-anchored,** **and** **spec-as-**
**source—with** **clear** **guidance** **on** **when** **each** **applies.** **Through**
**analysis** **of** **tools** **ranging** **from** **Behavior-Driven** **Development**
**frameworks** **to** **modern** **AI-assisted** **toolkits** **like** **GitHub** **Spec**
**Kit,** **we** **demonstrate** **how** **the** **spec-first** **philosophy** **maps** **to** **real**
**implementations. We present case studies from API development,**
**enterprise** **systems,** **and** **embedded** **software,** **illustrating** **how**
**different** **domains** **apply** **SDD.** **We** **conclude** **with** **a** **decision**
**framework** **helping** **practitioners** **determine** **when** **SDD** **provides**
**value** **and** **when** **simpler** **approaches** **suffice.**

_**Index**_ _**Terms**_ **—Spec-Driven** **Development,** **AI-Assisted** **Coding,**
**Behavior-Driven** **Development,** **Test-Driven** **Development,** **API**
**Design** **First,** **Software** **Specifications**

I. INTRODUCTION

For decades, code has been the king of software development. Requirements documents exist, but they drift. Design
diagrams are drawn, but they rot. Tests are written, but often
after the fact. The code—whatever it actually does—becomes
the de facto truth of the system.

This code-centric reality has consequences. When a new
developer asks “what should this function do?” the answer
is often “read the code.” When a stakeholder asks “does the
system meet our requirements?” the answer requires reverseengineering intent from implementation. When an AI coding
assistant is asked to add a feature, it must guess what the
developer wants from a vague prompt.

Spec-driven development (SDD) [2], [4] offers an alternative: _make_ _the_ _specification_ _the_ _source_ _of_ _truth,_ _and_ _let_ _code_
_derive_ _from_ _it_ . Instead of coding first and documenting later
(or never), teams write clear specifications of intended behavior, then generate, implement, or verify code against those
specifications. The spec becomes the authoritative description
that both humans and machines use to understand, build, and
maintain the system.

_A._ _The_ _AI_ _Catalyst_

While spec-first thinking is not new—Test-Driven Development (TDD) and Behavior-Driven Development (BDD) have

advocated for it for years—the emergence of AI coding assistants [15], [28] has made SDD newly relevant. The problem
is simple: AI models are excellent at pattern completion but
poor at mind reading.

Consider a developer who prompts an AI with: “Add photo
sharing to my app.” The AI must guess: What format? What
permissions model? What size limits? Cloud storage or local?
Compression? The result is often plausible-looking code that
makes dozens of unstated assumptions—many of them wrong.
This is what practitioners call “vibe coding”—relying on
loose prompts that lead to inconsistent or erroneous outputs
from LLMs. By providing AI with unambiguous, executable
contracts, SDD enhances the reliability of coding agents and
opens new avenues for scalable software creation.

Now consider the same request with a specification: “Users
can upload JPEG or PNG photos up to 10MB. Photos are
stored in S3 with user-ID-prefixed keys. Only the uploader
can delete their photos. Photos are resized to 1024px max
dimension on upload.” The AI now has enough information
to generate code that matches intent.

_B._ _What_ _This_ _Paper_ _Provides_

This paper serves as a practitioner’s guide to spec-driven
development. We begin by defining clear levels of specification rigor—spec-first, spec-anchored, and spec-as-source—and
articulating when each approach applies. We then present a
practical workflow for implementing SDD, examining how the
approach works both with and without AI assistance. A survey
of tools and frameworks follows, ranging from traditional
BDD frameworks to modern AI-assisted toolkits. Case studies
illustrate SDD in action across API development, enterprise
systems, and embedded software domains. Finally, we provide
guidance on when SDD delivers value and when simpler
approaches suffice.

II. THE SPECIFICATION SPECTRUM

Not all spec-driven approaches are equal. Teams adopt
different levels of rigor depending on their needs, tooling,
and domain constraints. Figure 1 illustrates the spectrum
from traditional code-first development to fully spec-as-source
approaches. Understanding where your team falls on this
spectrum—and where it should be—is the first step in adopting
SDD effectively.

_A._ _Spec-First:_ _Guided_ _Initial_ _Development_

Spec-first represents the entry point to SDD. Before writing
code, the developer or team articulates what the code should
do, typically as a user story with acceptance criteria, a BDD
scenario, or a detailed requirements document. The spec
guides implementation, but once the code is written and tests
pass, the spec may be discarded or allowed to drift.

The defining characteristic of spec-first development is
that the specification is written before implementation begins,
ensuring that developers have a clear target before they start
coding. However, the code becomes the primary artifact postimplementation, and the spec may become outdated as the
code evolves through subsequent iterations. This approach
carries a lower maintenance burden than stronger specification
disciplines, making it practical for teams that cannot commit
to ongoing spec maintenance.

Spec-first works particularly well for initial feature development when working with AI coding assistants. The
upfront spec prevents the AI from guessing at requirements,
dramatically improving the quality of generated code. It is also
valuable for prototypes and one-off features where the cost of
maintaining a spec alongside code indefinitely is not justified.
However, spec-first does not protect against drift over time—
if the codebase will be maintained long-term, teams should
consider spec-anchored approaches.

_B._ _Spec-Anchored:_ _Living_ _Documentation_

In this approach, the specification and code evolve together
as equal partners. Tests enforce the alignment between them,
with BDD scenarios commonly serving as automated tests
that run on every commit. The spec serves as always-upto-date documentation that developers and stakeholders can
trust. However, maintaining this alignment requires discipline
and tooling support—teams must commit to updating specs
whenever behavior changes.

Spec-anchored is the sweet spot for most production systems. It provides the benefits of clear documentation and
verifiable requirements without demanding that code be fully
generated from specifications. BDD frameworks like Cucumber exemplify this approach, enabling teams to write humanreadable scenarios that execute as automated tests. For API
development, OpenAPI specifications paired with contract testing tools like Specmatic achieve the same alignment between
spec and implementation.

_C._ _Spec-as-Source:_ _Humans_ _Edit_ _Specs,_ _Machines_ _Generate_
_Code_

Spec-anchored development treats the spec as a living
document that evolves with the codebase. When a feature
changes, the spec is updated first or simultaneously with the
code. Automated checks—typically in the form of tests derived
from the spec—ensure that spec and code remain aligned. If
they drift, tests fail, providing immediate feedback that the
system’s documentation no longer reflects its behavior.

Spec-as-source represents the most radical form of SDD.
The specification becomes, in effect, the source code—just
expressed at a higher level of abstraction. Developers think in
terms of requirements and behavior; machines translate that
into executable code. If you want to change functionality, you
change the spec and regenerate—you never edit the generated
code directly.

This approach, drawing on Design by Contract principles [24], fundamentally inverts the traditional relationship
between specs and code: the specification is the primary
artifact, and code is entirely derived from it. Manual code
editing is either prohibited or confined to well-defined extension points. This requires mature, trusted generation tooling—
developers must have confidence that generated code correctly
implements the spec. In return, drift is eliminated by design:
since code is regenerated rather than manually edited, spec
and code are always aligned by construction.

Spec-as-source is already standard practice in domains with
well-defined code generation, such as generating API server
stubs from OpenAPI specifications, or producing certified embedded code from Simulink models. In the automotive industry, engineers routinely build control algorithms in Simulink,
verify behavior at the model level through simulation, and
generate certified C code that nobody hand-edits. Emerging AI
tools like Tessl aim to extend this approach to general software
development, representing a future where specifications truly
become “the new source code.” However, adopting spec-as

_What_ _is_ _the_ _source_ _of_ _truth?_

**Ad-hoc** **Spec-First** **Spec-Anchored** **Spec-as-Source**

Spec maintained

alongside code

Sync enforced

Spec is the code

Generate only
Never edit code

Code first
Docs later
Drift common

Spec guides

initial build
May abandon

Increasing specification authority _→_

Fig. 1. The specification spectrum. Moving right increases the authority of specifications over code, but also increases the discipline required to maintain
alignment.

source requires high trust in generation quality and is currently
practical only in domains where that trust has been established.

III. THE SDD WORKFLOW

How does spec-driven development work in practice? While
specific tools vary, a common workflow emerges across SDD
approaches. Figure 2 illustrates the four core phases. The key
insight is that each phase produces an artifact that constrains
and guides the next, creating a chain of accountability from
intent to implementation.

Human review Human review Human review Automated + Human

cover essential cases without over-specifying. Effective specs
emphasize clarity, modularity, and self-checks that help guide
AI agents during implementation.

Refine spec if needed

Fig. 2. The SDD workflow. Each phase produces an artifact that guides the
next. Human review at each checkpoint ensures alignment with intent.

_A._ _Phase_ _1:_ _Specify_

The specify phase answers a fundamental question: _What_
_should the software do?_ The output is a functional specification
describing behavior, requirements, and acceptance criteria—
crucially, without prescribing implementation details. This
separation of “what” from “how” is essential to SDD’s power.
