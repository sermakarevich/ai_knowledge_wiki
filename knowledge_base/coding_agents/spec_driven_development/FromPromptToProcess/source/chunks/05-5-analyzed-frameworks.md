# **5 Analyzed Frameworks**

### **5 Analyzed Frameworks**

This section characterizes the six object-frameworks selected by the directed search (Section 2):
GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty and Reversa.
We describe each one from its official documentation and repository and situate it within the six

dimensions of the taxonomy (Section 4).
**GitHub** **Spec** **Kit.** GitHub Spec Kit operationalizes Spec-Driven Development. The central
idea, per the documentation, is direct: describe what to build, refine through structured phases
and let code agents implement from these artifacts [11]. The repository organizes commands
such as constitution, specification, plan, tasks and implementation, plus optional clarification,
analysis and checklist commands [10]. The framework also bets on multiple integrations with
code agents and IDEs.

In the taxonomy, Spec Kit stands out in specification and portability. The specification is a
source of truth, not a disposable document. The Spec, Plan, Tasks and Implement cycle shortens
the distance between natural language and the agent’s action, creating reviewable intermediate
artifacts. Portability appears in the support for several tools and in the attempt to make SDD a
stack-independent methodology.


9

Spec Kit also speaks to an emerging literature on SDD. Piskala [23] describes the passage from
code as the primary artifact to the specification as a development contract; Taghavi and Bhavani

[27] show that SDD pipelines gain from grounding and validation hooks in large repositories.
The biggest fragility of Spec Kit is depending on the agent interpreting the artifacts well. A
clear specification helps, but does not guarantee that implementation, tests and maintenance
stay aligned without additional checks.
**OpenSpec.** OpenSpec positions itself as a lightweight specification-driven development framework, with an emphasis on simplicity, unified specification and lower process overhead [21, 22].
The official repository describes the goal of aligning human and AI on the requirements before
starting to code, with support for dozens of code assistants through slash commands and a
structured change-management flow [8].

In the taxonomy, OpenSpec weighs more in specification and portability, with a deliberately
lean profile. The declared differentiator is to reduce process friction: instead of many artifacts
and phases, it concentrates the intention into a single specification and into traceable change
proposals. Portability appears in the compatibility with many assistants, which positions the
framework as a thin layer over the agent. The trade-off is covering less process in complex
scenarios. The low overhead that makes it attractive for pointwise changes may fall short when
the project requires more elaborate roles, architecture and validation.
**BMAD** **Method.** The BMAD Method is an open framework aimed at agile development with
AI. Its unit of organization is not the individual agent, but an ecosystem of modules, workflows,
skills and artifacts. The documentation describes a phased flow, with optional analysis, planning,
solution, implementation and a quick flow for smaller tasks [4]. The official repository presents
the framework as an approach to AI-native development, with specialized agents, structured
workflows and installation via `npx` `bmad-method` `install` [5].

In the taxonomy, BMAD stands out in roles, specification and context. Its agents represent
classic software development functions: analyst, product manager, architect, developer, UX
designer and technical writer. Each role triggers workflows that produce documents or decisions
for the next phase. This progression matters because it prevents the implementation agent
from operating only on a short instruction. The architecture informs stories; stories inform
implementation; reviews and readiness checks act as gates.

The biggest strength of BMAD is to turn human-AI collaboration into a process recognizable
by software teams. Instead of replacing agile practices, it tries to make PRDs, architecture, epics,
stories and reviews consumable by agents. The biggest fragility, from a research standpoint, is
that its effectiveness depends on usage discipline and on independent empirical evaluation. The
framework offers structure, but it is still necessary to measure when this structure improves
quality, time, cost, maintenance and alignment.
**Get** **Shit** **Done** **(GSD).** Get Shit Done (GSD) presents itself as a lightweight system of
meta-prompting, context engineering and specification-driven development for use with Claude
Code [12]. Instead of defining its own platform, GSD operates as a layer of commands and
conventions over the agent, focused on structuring the context provided to the model and on
turning broad requests into specifications and executable steps.

In the taxonomy, GSD weighs above all in context, with only partial specification. It treats
context assembly as an explicit engineering task: it decides what the agent should read, in what
order and under which framing before acting. This brings it closer to the grounding concerns
discussed in the SDD literature [27]. Because it is strongly coupled to a specific agent, its
portability is more limited than that of Spec Kit or OpenSpec, and its effectiveness depends
on the quality of the prompt conventions adopted by the team. The repository also signals
a maintenance move to a new organization, which illustrates the volatility typical of recent
community frameworks.
**Spec Kitty.** Spec Kitty is an open-source command-line tool for specification-driven development
with code agents [24]. It turns product requirements into repeatable workflows: it keeps


10

specifications, plans and tasks inside the repository itself (in a dedicated directory) and uses git
worktrees to isolate the implementation work. The declared flow follows the steps spec, plan,
tasks, next, review, accept and merge, and the framework announces support for multiple agents,
among them Claude, Cursor and Gemini.

In the taxonomy, Spec Kitty covers specification, roles and validation, with a distinctive trait
in execution: the worktrees, which isolate work packages for agents to execute in a controlled
way, with review and acceptance before the merge. This design inserts human control points
into the flow and brings it closer to code-review practices. The main caveat is the still modest
traction compared to the others (included at the threshold of the traction filter of Section 2),
which leaves its maturity and adoption open.
**Reversa.** Reversa occupies a distinct position. It does not start from a new product idea, but from
legacy systems whose operational knowledge is embedded in the code. The framework proposes
reverse documentation engineering to convert legacy software into operational specifications for
AI agents [19]. The approach connects to traditions of reverse engineering and design recovery

[6], but swaps the main consumer of the documentation: no longer the human, but the agent
that needs to maintain, migrate or evolve the system.

In the taxonomy, Reversa is relevant above all in context and specification, with only partial
validation via confidence and gap labels. It treats legacy code as a source of evidence and
produces artifacts with traceability, confidence and gaps. This emphasis is crucial because the
agent tends to fill absences with plausible inferences. By labeling uncertainty, the framework
tries to prevent a generated specification from seeming more reliable than it is.

The conceptual contribution of Reversa is to show that AI frameworks for software should not
be limited to greenfield. Many real environments are brownfield or legacy-first. In these cases,
the central problem is not generating code from an idea, but recovering operational contracts
before letting the agent modify the system. The main limitation is that the evaluation still needs
to grow to multiple systems, languages, domains and levels of preexisting documentation.
**Positioning** **synthesis.** The six frameworks occupy complementary positions in the space of
support for AI development. Spec Kit and OpenSpec compete as SDD toolkits and methodologies,
with OpenSpec being lighter and Spec Kit more complete in phases and portability. BMAD
organizes the cycle by agile roles and artifacts. GSD concentrates on context engineering over a
specific agent. Spec Kitty inserts isolation by worktrees and review points into the SDD flow.
Reversa recovers operational contracts from legacy. The proposed taxonomy accommodates these
formats without reducing them to a single list of AI tools for code, and prepares the dimensional
comparison of the next section.
