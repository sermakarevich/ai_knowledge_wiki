# How Spec-Driven Development Changes AI-Assisted Development

**Article:** [How Spec-Driven Development Changes AI-Assisted Development](https://shiftmag.dev/the-real-source-of-truth-is-no-longer-code-its-the-specifications-10863/) — ShiftMag

## Human Readable TL;DR

When developers ask AI tools to write code directly, the reasons behind the solution disappear into the code and later changes become slow and fragile. The article argues for writing down what the program should do in clear, well organized descriptions first, and then letting the AI build the code from those descriptions. When something outside the team changes and breaks the program, only a small change to the description is needed before the code is rebuilt. People check the descriptions carefully while the AI does most of the detailed writing and checking work.

## TL;DR

The article presents spec-driven development as a shift from prompt-driven coding, where decisions are embedded directly in implementation and original intent is lost to later agents, to a workflow where a natural-language spec is the only source of truth from which the system is built and validated. Intent persists in a simpler and more readable form, so teams maintain specs instead of code and regenerate the code from them, with the agent drafting specs incrementally and the developer reviewing and shaping them. Codeplain's experience over 2.5 years is used as evidence: good specs are complete, precise, unambiguous, conflict-free, and structured into smaller units of reasonable complexity, and validation is done through black-box tests written entirely from the specifications. The approach is positioned as strongest where behavior can be checked fully against the spec without a human in the loop, such as integrations, scrapers, and ETLs, while user interfaces and other domains without full automated validation remain areas for caution.

---

## Problem & Motivation

Classic AI-assisted development generates code quickly but leaves maintenance at the level of code, where the intent behind the original solution is no longer available to the coding agent. This becomes especially costly for integrations, because teams must become experts in third-party systems without creating differentiated value, and they must constantly patch code against systems they do not control. Around 5% of integrations break each month due to changes in outside systems, so a growing portfolio of integrations turns into a continuous repair burden. Spec-driven development is motivated by the need to preserve intent in a durable and readable place, to make behavior checkable against that intent, and to reduce maintenance to small, controlled edits followed by automated rebuilding and validation.

## Main Original Ideas

1. **Specs as the only source of truth.** The central move is to raise the level of abstraction by defining the necessary detail in natural language and treating the spec as the authoritative definition from which the system is built and validated. Intent therefore persists in a simpler and more readable form, and the daily work becomes maintaining specs instead of code while regenerating code from them.

2. **Agent-drafted, human-reviewed specs through agentic skills.** The article recognizes that developers dislike writing specs from scratch but are willing to read them thoroughly, so agentic skills make the workflow workable by having the agent draft the spec incrementally while the developer reviews and shapes it. This division of labor reflects Codeplain's finding that engineers are not especially good at writing precise specs while AI agents are, which justifies building dedicated skills for writing and validating specs.

3. **Structured specs plus spec-derived validation.** Good specs are described as complete, precise, unambiguous, free of conflicting requirements, and split into smaller chunks of reasonable complexity, because free-form specs force the agent to process everything at once and make requirements hard to validate. Structuring into units makes the spec both readable and checkable, and Codeplain's ***plain language is presented as a way for engineers to express intent precisely and retain control. Validation then follows from the spec itself: the generator builds the code and, more importantly, confirms conformance through black-box tests written entirely from the specifications and executed against the built code, leaving the engineer to review the specs, inspect generated test scenarios, and perform manual testing.

4. **Integrations as the beachhead for review-the-spec-not-the-code.** Integrations are framed as a strong fit because large language models already know third-party systems well and agents are good at researching the domain, understanding APIs, and checking implementations against current documentation. Once an integration is fully defined in a spec, maintenance collapses to reviewing spec changes while the rest is automated, with third-party changes usually requiring only a very small spec edit before regeneration. The same logic is extended to scraper development and ETLs, where full validation without a human in the loop is possible, while domains such as user interfaces are treated as premature for the same level of trust.

## Key Findings

Codeplain's scaling experience shows that maintenance, not initial generation, is where direct code generation breaks down, and that fully specified integrations are easier and faster to maintain because the review cycle reduces to changes in specs. The 5%-per-month breakage rate for integrations quantifies the maintenance pressure, while the reported 2.5 years of practice supports the claim that agent-assisted spec authoring plus thorough human spec review is a workable operating model. The validation finding is that careful spec review does much of the quality work upfront, after which spec-derived black-box testing can carry conformance checking, with manual testing and optional inspection of generated scenarios providing residual assurance.

## Suggestions & Future Directions

Teams should adopt review-the-spec-not-the-code first where implementation can be validated completely against the spec without human involvement, starting with integrations and adjacent verticals such as scrapers and ETLs. They should remain careful wherever full validation is not possible today, with anything involving a user interface given as the cautionary example. The outlook offered is that tooling for those harder domains needs to mature further, but that progress is moving quickly, alongside continued investment in agentic skills for writing and validating specs and in precise specification languages that preserve engineer control.

## Authors & Institutions

The wiki material does not name individual authors and attributes the perspective to the Codeplain team as interviewed in the ShiftMag article, with Codeplain presented as the organization developing the spec-driven platform, ***plain language, agentic spec skills, and spec-conformant code generator described in the piece.
