> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants
**In one sentence:** Spec-driven development (SDD) inverts the code-first workflow by making specifications the source of truth and code a generated or verified secondary artifact, with three levels of rigor — spec-first, spec-anchored, and spec-as-source — made newly relevant by AI coding assistants that need unambiguous contracts.
## Key points
- SDD treats specifications as the source of truth and code as a generated or verified secondary artifact, instead of coding first and documenting later (or never).
- The paper defines three levels of specification rigor — spec-first, spec-anchored, and spec-as-source — with guidance on when each applies, from initial development to fully generated code.
- AI coding assistants are the catalyst for SDD because they are "excellent at pattern completion but poor at mind reading," so vague prompts produce "vibe coding" with dozens of unstated, often wrong assumptions.
- A precise photo-sharing spec — JPEG or PNG up to 10MB, S3 storage with user-ID-prefixed keys, delete-only-by-uploader, resize to 1024px max dimension — gives AI enough information to generate code that matches intent.
- Spec-first means the spec (user story with acceptance criteria, BDD scenario, or requirements document) is written before implementation to guide the initial build, but code becomes primary afterward and drift is allowed; it has lower maintenance burden and fits prototypes and AI-assisted first builds.
- Spec-anchored means spec and code evolve together as equal partners with tests enforcing alignment (e.g., Cucumber scenarios run on every commit; OpenAPI plus Specmatic contract testing), providing trusted living documentation at the cost of discipline and tooling.
- Spec-as-source means humans edit only specs and machines generate code — manual editing prohibited or confined to extension points — eliminating drift by construction but requiring mature trusted generation; standard for OpenAPI server stubs and Simulink-generated certified embedded/automotive C code, with Tessl aiming to extend it to general software.
- The SDD workflow has four core phases where each phase produces an artifact that constrains and guides the next, with human review at each checkpoint; Phase 1 Specify answers "What should the software do?" without prescribing implementation ("what" not "how").
---
## Abstract and index terms
The paper's abstract states the thesis: "what if specifications—not code—were the primary artifact of software development?" It promises "a comprehensive guide to SDD, covering its principles, workflow patterns, and supporting tools," presenting "three levels of specification rigor—spec-first, spec-anchored, and spec-as-source," analyzing "tools ranging from Behavior-Driven Development frameworks to modern AI-assisted toolkits like GitHub Spec Kit," with "case studies from API development, enterprise systems, and embedded software" and "a decision framework helping practitioners determine when SDD provides value and when simpler approaches suffice."

Index Terms from the chunk: Spec-Driven Development, AI-Assisted Coding, Behavior-Driven Development, Test-Driven Development, API Design First, Software Specifications.

**Covers:** Abstract + Index Terms

## I. Introduction — code as de facto truth
The chunk states the code-centric status quo verbatim:

> "For decades, code has been the king of software development. Requirements documents exist, but they drift. Design diagrams are drawn, but they rot. Tests are written, but often after the fact. The code—whatever it actually does—becomes the de facto truth of the system."

Consequences listed:

- New developer asks "what should this function do?" — answer is often "read the code."
- Stakeholder asks "does the system meet our requirements?" — requires "reverse-engineering intent from implementation."
- AI assistant asked to add a feature "must guess what the developer wants from a vague prompt."

SDD alternative, quoted: "_make the specification the source of truth, and let code derive from it_." Teams "write clear specifications of intended behavior, then generate, implement, or verify code against those specifications," so the spec is "the authoritative description that both humans and machines use to understand, build, and maintain the system."

**Covers:** Section I. INTRODUCTION

## A. The AI catalyst — from vibe coding to executable contracts
Spec-first thinking is not new — the chunk cites Test-Driven Development (TDD) and Behavior-Driven Development (BDD) as prior advocates — but "the emergence of AI coding assistants [15], [28] has made SDD newly relevant."

Mechanism, verbatim: "AI models are excellent at pattern completion but poor at mind reading."

Vague-prompt example, verbatim: "Add photo sharing to my app." The AI must guess: "What format? What permissions model? What size limits? Cloud storage or local? Compression?" Result: "often plausible-looking code that makes dozens of unstated assumptions—many of them wrong." The chunk names this: "what practitioners call 'vibe coding'—relying on loose prompts that lead to inconsistent or erroneous outputs from LLMs."

Contrast with SDD: "By providing AI with unambiguous, executable contracts, SDD enhances the reliability of coding agents and opens new avenues for scalable software creation."

Precise-spec example, verbatim:

> "Users can upload JPEG or PNG photos up to 10MB. Photos are stored in S3 with user-ID-prefixed keys. Only the uploader can delete their photos. Photos are resized to 1024px max dimension on upload."

Claim: "The AI now has enough information to generate code that matches intent."

| Vague prompt | Precise spec |
|---|---|
| "Add photo sharing to my app." | JPEG or PNG, up to 10MB; S3 with user-ID-prefixed keys; delete only by uploader; resize to 1024px max dimension on upload |
| AI guesses format, permissions, size limits, storage, compression | AI has enough information to match intent |
| Dozens of unstated assumptions, many wrong ("vibe coding") | Unambiguous, executable contract improves reliability of coding agents |

**Covers:** Section I.A. The AI Catalyst

## B. What this paper provides
Quoted scope: "This paper serves as a practitioner's guide to spec-driven development." Steps listed in the chunk:

1. Defining "clear levels of specification rigor—spec-first, spec-anchored, and spec-as-source—and articulating when each approach applies."
2. Presenting "a practical workflow for implementing SDD, examining how the approach works both with and without AI assistance."
3. Surveying "tools and frameworks ... ranging from traditional BDD frameworks to modern AI-assisted toolkits."
4. Case studies "across API development, enterprise systems, and embedded software domains."
5. Providing "guidance on when SDD delivers value and when simpler approaches suffice."

**Covers:** Section I.B. What This Paper Provides

## II. The specification spectrum
Claim: "Not all spec-driven approaches are equal. Teams adopt different levels of rigor depending on their needs, tooling, and domain constraints." Figure 1 (described in text) shows "the spectrum from traditional code-first development to fully spec-as-source approaches." First step: "Understanding where your team falls on this spectrum—and where it should be."

Figure 1 ladder reconstructed from the chunk text ("What is the source of truth?" / "Increasing specification authority →"):

| Ad-hoc (code-first) | Spec-First | Spec-Anchored | Spec-as-Source |
|---|---|---|---|
| Code first, docs later, drift common | Spec guides initial build, may abandon | Spec maintained alongside code, sync enforced | Spec is the code; generate only, never edit code |

Caption paraphrased from the chunk: "Moving right increases the authority of specifications over code, but also increases the discipline required to maintain alignment."

**Covers:** Section II. THE SPECIFICATION SPECTRUM (intro)

## A. Spec-First: guided initial development
Definition: "Spec-first represents the entry point to SDD. Before writing code, the developer or team articulates what the code should do, typically as a user story with acceptance criteria, a BDD scenario, or a detailed requirements document."

Mechanism:

- "The specification is written before implementation begins, ensuring that developers have a clear target before they start coding."
- "The spec guides implementation, but once the code is written and tests pass, the spec may be discarded or allowed to drift."
- "The code becomes the primary artifact post-implementation, and the spec may become outdated as the code evolves."

Trade-off: "carries a lower maintenance burden than stronger specification disciplines, making it practical for teams that cannot commit to ongoing spec maintenance."

When it fits:

- "particularly well for initial feature development when working with AI coding assistants. The upfront spec prevents the AI from guessing at requirements, dramatically improving the quality of generated code."
- "valuable for prototypes and one-off features where the cost of maintaining a spec alongside code indefinitely is not justified."

Limitation: "does not protect against drift over time—if the codebase will be maintained long-term, teams should consider spec-anchored approaches."

**Covers:** Section II.A. Spec-First

## B. Spec-Anchored: living documentation
Definition: "the specification and code evolve together as equal partners. Tests enforce the alignment between them, with BDD scenarios commonly serving as automated tests that run on every commit."

Properties:

- "The spec serves as always-up-to-date documentation that developers and stakeholders can trust."
- "maintaining this alignment requires discipline and tooling support—teams must commit to updating specs whenever behavior changes."
- "the sweet spot for most production systems. It provides the benefits of clear documentation and verifiable requirements without demanding that code be fully generated from specifications."

Tool examples verbatim from the chunk:

- "BDD frameworks like Cucumber exemplify this approach, enabling teams to write human-readable scenarios that execute as automated tests."
- "For API development, OpenAPI specifications paired with contract testing tools like Specmatic achieve the same alignment between spec and implementation."

The chunk also states the update rule: "When a feature changes, the spec is updated first or simultaneously with the code. Automated checks—typically in the form of tests derived from the spec—ensure that spec and code remain aligned. If they drift, tests fail, providing immediate feedback that the system's documentation no longer reflects its behavior."

**Covers:** Section II.B. Spec-Anchored

## C. Spec-as-Source: humans edit specs, machines generate code
Radical claim: "Spec-as-source represents the most radical form of SDD. The specification becomes, in effect, the source code—just expressed at a higher level of abstraction. Developers think in terms of requirements and behavior; machines translate that into executable code. If you want to change functionality, you change the spec and regenerate—you never edit the generated code directly."

Design basis: "drawing on Design by Contract principles [24], fundamentally inverts the traditional relationship between specs and code: the specification is the primary artifact, and code is entirely derived from it."

Constraints:

- "Manual code editing is either prohibited or confined to well-defined extension points."
- "requires mature, trusted generation tooling—developers must have confidence that generated code correctly implements the spec."
- "In return, drift is eliminated by design: since code is regenerated rather than manually edited, spec and code are always aligned by construction."
- "requires high trust in generation quality and is currently practical only in domains where that trust has been established."

Established examples verbatim:

- "generating API server stubs from OpenAPI specifications"
- "producing certified embedded code from Simulink models"
- "In the automotive industry, engineers routinely build control algorithms in Simulink, verify behavior at the model level through simulation, and generate certified C code that nobody hand-edits."

Future direction: "Emerging AI tools like Tessl aim to extend this approach to general software development, representing a future where specifications truly become 'the new source code.'"

**Covers:** Section II.C. Spec-as-Source

## III. The SDD workflow (start) — Phase 1: Specify
General workflow claim: "a common workflow emerges across SDD approaches. Figure 2 illustrates the four core phases. The key insight is that each phase produces an artifact that constrains and guides the next, creating a chain of accountability from intent to implementation." Checkpoints: "Human review at each checkpoint ensures alignment with intent" (Figure 2 labels in the chunk include "Human review," "Human review," "Human review," "Automated + Human," and "Refine spec if needed").

Phase 1 Specify:

- Question answered, verbatim: "_What should the software do?_"
- Output: "a functional specification describing behavior, requirements, and acceptance criteria—crucially, without prescribing implementation details."
- Principle: "This separation of 'what' from 'how' is essential to SDD's power."
- Quality note preserved from the chunk fragment: "cover essential cases without over-specifying. Effective specs emphasize clarity, modularity, and self-checks that help guide AI agents during implementation."

**Covers:** Section III. THE SDD WORKFLOW through III.A. Phase 1: Specify (chunk ends mid-sentence at "without prescribing implementation details / separation of 'what' from 'how'")
