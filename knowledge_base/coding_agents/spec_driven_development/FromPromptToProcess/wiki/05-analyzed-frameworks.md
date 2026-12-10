[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Analyzed Frameworks
**In one sentence:** The six selected frameworks — GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty and Reversa — occupy complementary positions across the six taxonomy dimensions, from full SDD phase cycles and agile role ecosystems to context-engineering layers, worktree-isolated execution, and legacy reverse-documentation.
## Key points
- The section characterizes six object-frameworks selected by the directed search (Section 2): GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty and Reversa, each described from its official documentation and repository and situated within the six taxonomy dimensions (Section 4).
- GitHub Spec Kit operationalizes Spec-Driven Development via a Spec, Plan, Tasks and Implement cycle (plus constitution, specification, clarification, analysis and checklist commands) where the specification is a source of truth, but its fragility is dependence on the agent interpreting the artifacts well.
- OpenSpec is a deliberately lean, lightweight SDD framework that concentrates intent into a single specification plus traceable change proposals and supports dozens of assistants via slash commands, trading full process coverage for lower overhead.
- BMAD Method organizes AI-native agile development not around a single agent but around an ecosystem of modules, workflows, skills and artifacts, with classic roles (analyst, product manager, architect, developer, UX designer, technical writer) and phased analysis → planning → solution → implementation flows gated by reviews and readiness checks.
- Get Shit Done (GSD) is a meta-prompting and context-engineering layer over Claude Code that treats context assembly — what the agent reads, in what order, under which framing — as an explicit engineering task, with only partial specification and more limited portability.
- Spec Kitty stores specifications, plans and tasks inside the repository in a dedicated directory and isolates implementation in git worktrees through a spec, plan, tasks, next, review, accept and merge flow with support for Claude, Cursor and Gemini, but has only threshold-level traction.
- Reversa starts from legacy rather than greenfield systems, using reverse documentation engineering to convert legacy code into traceable operational specifications with confidence and gap labels so generated specs do not seem more reliable than they are.
---
## GitHub Spec Kit
**Covers:** Section 5, GitHub Spec Kit

GitHub Spec Kit operationalizes Spec-Driven Development. The central idea, per the documentation, is direct:

> "describe what to build, refine through structured phases and let code agents implement from these artifacts" [11]

The repository organizes commands such as constitution, specification, plan, tasks and implementation, plus optional clarification, analysis and checklist commands [10]. The framework also bets on multiple integrations with code agents and IDEs.

In the taxonomy, Spec Kit stands out in specification and portability:

- Specification is a source of truth, not a disposable document.
- The Spec, Plan, Tasks and Implement cycle shortens the distance between natural language and the agent's action, creating reviewable intermediate artifacts.
- Portability appears in support for several tools and in the attempt to make SDD a stack-independent methodology.

The chunk situates Spec Kit in an emerging SDD literature: Piskala [23] describes the passage from code as the primary artifact to the specification as a development contract; Taghavi and Bhavani [27] show that SDD pipelines gain from grounding and validation hooks in large repositories.

Biggest fragility: depending on the agent interpreting the artifacts well — a clear specification helps, but does not guarantee that implementation, tests and maintenance stay aligned without additional checks.

## OpenSpec
**Covers:** Section 5, OpenSpec

OpenSpec positions itself as a lightweight specification-driven development framework, with an emphasis on simplicity, unified specification and lower process overhead [21, 22]. The official repository describes the goal of aligning human and AI on the requirements before starting to code, with support for dozens of code assistants through slash commands and a structured change-management flow [8].

In the taxonomy, OpenSpec weighs more in specification and portability, with a deliberately lean profile:

- Declared differentiator is to reduce process friction: instead of many artifacts and phases, it concentrates the intention into a single specification and into traceable change proposals.
- Portability appears in compatibility with many assistants, positioning the framework as a thin layer over the agent.
- Trade-off is covering less process in complex scenarios: the low overhead attractive for pointwise changes may fall short when the project requires more elaborate roles, architecture and validation.

## BMAD Method
**Covers:** Section 5, BMAD Method

The BMAD Method is an open framework aimed at agile development with AI. Its unit of organization is not the individual agent, but an ecosystem of modules, workflows, skills and artifacts. The documentation describes a phased flow, with optional analysis, planning, solution, implementation and a quick flow for smaller tasks [4]. The official repository presents the framework as an approach to AI-native development, with specialized agents, structured workflows and installation via `npx bmad-method install` [5].

In the taxonomy, BMAD stands out in roles, specification and context:

- Agents represent classic software development functions: analyst, product manager, architect, developer, UX designer and technical writer.
- Each role triggers workflows that produce documents or decisions for the next phase.
- Progression matters because it prevents the implementation agent from operating only on a short instruction: the architecture informs stories; stories inform implementation; reviews and readiness checks act as gates.

Biggest strength: turning human-AI collaboration into a process recognizable by software teams — instead of replacing agile practices, it tries to make PRDs, architecture, epics, stories and reviews consumable by agents. Biggest fragility, from a research standpoint: effectiveness depends on usage discipline and on independent empirical evaluation; it is still necessary to measure when this structure improves quality, time, cost, maintenance and alignment.

## Get Shit Done (GSD)
**Covers:** Section 5, Get Shit Done (GSD)

Get Shit Done (GSD) presents itself as a lightweight system of meta-prompting, context engineering and specification-driven development for use with Claude Code [12]. Instead of defining its own platform, GSD operates as a layer of commands and conventions over the agent, focused on structuring the context provided to the model and on turning broad requests into specifications and executable steps.

In the taxonomy, GSD weighs above all in context, with only partial specification:

- It treats context assembly as an explicit engineering task: it decides what the agent should read, in what order and under which framing before acting.
- This brings it closer to the grounding concerns discussed in the SDD literature [27].
- Because it is strongly coupled to a specific agent, its portability is more limited than that of Spec Kit or OpenSpec, and its effectiveness depends on the quality of the prompt conventions adopted by the team.
- The repository also signals a maintenance move to a new organization, illustrating the volatility typical of recent community frameworks.

## Spec Kitty
**Covers:** Section 5, Spec Kitty

Spec Kitty is an open-source command-line tool for specification-driven development with code agents [24]. It turns product requirements into repeatable workflows: it keeps specifications, plans and tasks inside the repository itself (in a dedicated directory) and uses git worktrees to isolate the implementation work. The declared flow follows the steps spec, plan, tasks, next, review, accept and merge, and the framework announces support for multiple agents, among them Claude, Cursor and Gemini.

In the taxonomy, Spec Kitty covers specification, roles and validation, with a distinctive trait in execution:

- The worktrees isolate work packages for agents to execute in a controlled way, with review and acceptance before the merge.
- This design inserts human control points into the flow and brings it closer to code-review practices.
- Main caveat is the still modest traction compared to the others (included at the threshold of the traction filter of Section 2), leaving its maturity and adoption open.

## Reversa
**Covers:** Section 5, Reversa

Reversa occupies a distinct position. It does not start from a new product idea, but from legacy systems whose operational knowledge is embedded in the code. The framework proposes reverse documentation engineering to convert legacy software into operational specifications for AI agents [19]. The approach connects to traditions of reverse engineering and design recovery [6], but swaps the main consumer of the documentation: no longer the human, but the agent that needs to maintain, migrate or evolve the system.

In the taxonomy, Reversa is relevant above all in context and specification, with only partial validation via confidence and gap labels:

- It treats legacy code as a source of evidence and produces artifacts with traceability, confidence and gaps.
- This emphasis is crucial because the agent tends to fill absences with plausible inferences; by labeling uncertainty, the framework tries to prevent a generated specification from seeming more reliable than it is.

Conceptual contribution: showing that AI frameworks for software should not be limited to greenfield — many real environments are brownfield or legacy-first, where the central problem is not generating code from an idea but recovering operational contracts before letting the agent modify the system. Main limitation: evaluation still needs to grow to multiple systems, languages, domains and levels of preexisting documentation.

## Positioning synthesis
**Covers:** Section 5, Positioning synthesis

The six frameworks occupy complementary positions in the space of support for AI development:

| Framework | Positioning in chunk |
| --- | --- |
| Spec Kit | SDD toolkit/methodology, more complete in phases and portability |
| OpenSpec | SDD toolkit/methodology, lighter than Spec Kit |
| BMAD Method | Organizes the cycle by agile roles and artifacts |
| GSD | Concentrates on context engineering over a specific agent |
| Spec Kitty | Inserts isolation by worktrees and review points into the SDD flow |
| Reversa | Recovers operational contracts from legacy |

The proposed taxonomy accommodates these formats without reducing them to a single list of AI tools for code, and prepares the dimensional comparison of the next section.
