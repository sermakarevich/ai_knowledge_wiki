> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Proposed Taxonomy
**In one sentence:** The paper organizes AI development frameworks into six complementary dimensions — specification, context, roles, execution, validation, and portability — chosen because they appear repeatedly, even under different names, in the six analyzed frameworks.
## Key points
- The taxonomy uses six dimensions — specification, context, roles, execution, validation, and portability — selected because they recur across the six analyzed frameworks (Section 5).
- Specification ranges from a weak extreme (just a prompt) to a strong extreme (a versioned set of requirements, acceptance criteria, plans, tasks, architecture, and policies), exemplified by Spec Kit's constitution, specification, plan, tasks, and implementation commands and BMAD's product brief, PRD, architecture, epics, stories, and code review.
- Context is what the agent must know before acting (documents, code, history, architectural decisions, local rules, collected evidence); Spec Kit Agents literature shows agents can go "blind to context" in large repositories, with probing and validation hooks reducing architectural violations and API hallucinations.
- Roles divide work among personas (analyst, product manager, architect, developer, QA, reviewer) to reduce prompt ambiguity; BMAD is the most explicit case with default agents for analysis, product, architecture, development, UX, and technical writing.
- Execution distinguishes frameworks that only guide from those that trigger tools, edit code, run tests, and touch interfaces; Spec Kitty goes furthest by isolating implementation in git worktrees before review and merge.
- Validation checks correctness, completeness, and alignment via checklists, automated tests, human review, evidence artifacts, screenshots, browser recordings, findings reports, and readiness gates; execution and validation can co-activate over the same mechanism (e.g., Spec Kitty worktrees isolate execution while pre-merge review and acceptance validate).
- Portability measures independence from a specific vendor, IDE, model, or format: Spec Kit, OpenSpec, BMAD, and Reversa are relatively portable (multiple agents/integrations/engines), while GSD is strongly coupled to a specific agent and Spec Kitty depends on its own repository conventions and git worktrees.
---
## Specification
**Covers:** Section 4 Proposed Taxonomy — Specification

Specification is how the framework turns human intention into artifacts that guide the agent. At the weak extreme, the specification is just a prompt. At the strong extreme, it is "a versioned set of requirements, acceptance criteria, plans, tasks, architecture and policies."

- Spec Kit makes this explicit: it organizes the cycle into commands such as constitution, specification, plan, tasks and implementation.
- BMAD bets on progressive artifacts, such as product brief, PRD, architecture, epics, stories and code review.
- Reversa changes the origin of the specification: instead of starting from a new product, it recovers operational specifications from existing systems.

## Context
**Covers:** Section 4 Proposed Taxonomy — Context

Context is how the framework decides what the agent should know before acting: documents, code, history, architectural decisions, local rules and collected evidence.

- The recent literature on Spec Kit Agents shows that agents can go "blind to context" in large repositories, and that probing and validation hooks reduce architectural violations and API hallucinations.
- Each framework solves this in its own way: BMAD builds context progressively across phases; Reversa extracts it from the legacy and labels it by confidence; GSD treats context assembly as an explicit engineering task, deciding what the agent reads and in what order before acting.

## Roles
**Covers:** Section 4 Proposed Taxonomy — Roles

Roles define specialization, authority and behavioral expectation. Multi-agent frameworks usually divide the work among personas: analyst, product manager, architect, developer, QA, reviewer. This division reduces prompt ambiguity and creates output expectations.

- BMAD is the most explicit case in the set, with default agents for analysis, product, architecture, development, UX and technical writing.
- Spec Kitty distributes the work into packages isolated by worktrees, with review and acceptance before the merge, inserting execution and control roles into the flow.
- The idea is not new: ChatDev and other multi-agent works already explored role decomposition before these frameworks.

## Execution
**Covers:** Section 4 Proposed Taxonomy — Execution

Execution says whether the framework only guides or also triggers tools, edits code, runs tests and touches interfaces. In modern agentic tools, this dimension is central: "the agent does not recommend, it changes the environment."

- SWE-agent showed the weight of agent-computer interfaces in real software engineering tasks; SWE-bench consolidated a benchmark on real GitHub issues.
- Among the support frameworks, Spec Kitty goes further: it isolates execution in git worktrees and lets agents implement work packages in a controlled way before review and merge.

## Validation
**Covers:** Section 4 Proposed Taxonomy — Validation

Validation gathers the mechanisms that check whether what was produced is correct, complete and aligned with the context: checklists, automated tests, human review, evidence artifacts, screenshots, browser recordings, findings reports and readiness gates.

- Spec Kit brings analysis and checklist commands; BMAD, PRD review, readiness checks and code review; Reversa makes confidence and gaps explicit; Spec Kitty places review and acceptance before the merge.
- This dimension is critical because "the agent can produce a plausible result without real adherence to the system."
- Execution and validation can co-activate over the same mechanism: Spec Kitty's worktrees isolate the implementation (execution), while requiring review and acceptance before the merge is validation.
- "We treat the six dimensions as complementary reading lenses, not as disjoint partitions; therefore the same feature may score in more than one dimension."

## Portability
**Covers:** Section 4 Proposed Taxonomy — Portability

Portability says whether the framework depends on a specific vendor, IDE, model or format.

- Spec Kit declares compatibility with several agents and integrations, making it a relatively portable layer over code assistants.
- OpenSpec announces support for dozens of code assistants and is even more portable because of its low overhead.
- BMAD also aims at installation in different AI-assisted tools, and Reversa emphasizes support for multiple coding engines.
- On the other side, GSD is strongly coupled to a specific agent, which reduces its portability; and Spec Kitty, although multi-agent, depends on its own repository conventions and on git worktrees.

## Table 4: Dimensions of the proposed taxonomy
**Covers:** Section 4, Table 4

| Dimension | Guiding question | Observable indicators |
| --- | --- | --- |
| Specification | How does intention become a work contract? | Specs, PRDs, plans, stories, tasks, acceptance criteria |
| Context | How does the agent know what is relevant? | Repository, docs, hooks, rules, memory, evidence, gaps |
| Roles | Who decides, who implements and who reviews? | Personas, agents, skills, responsibilities, authority |
| Execution | Does the framework act on the environment or only guide? | Code editing, commands, tests, browser, terminal, IDE |
| Validation | How are errors detected before becoming deliverables? | Tests, checklists, gates, artifacts, human review, confidence |
| Portability | Does the process survive outside one tool? | Multiple integrations, open formats, lock-in, local installation |
