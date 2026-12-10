# **4 Proposed Taxonomy**

### **4 Proposed Taxonomy**


Our taxonomy organizes AI development frameworks into six dimensions: specification, context,
roles, execution, validation and portability. We chose these six because they appear repeatedly,
even if under different names, in the six analyzed frameworks (Section 5).
**Specification.** Specification is how the framework turns human intention into artifacts that
guide the agent. At the weak extreme, the specification is just a prompt. At the strong extreme, it
is a versioned set of requirements, acceptance criteria, plans, tasks, architecture and policies. Spec
Kit makes this explicit: it organizes the cycle into commands such as constitution, specification,
plan, tasks and implementation [11, 10]. BMAD also bets on progressive artifacts, such as
product brief, PRD, architecture, epics, stories and code review [4]. Reversa changes the origin
of the specification. Instead of starting from a new product, it recovers operational specifications
from existing systems [19].
**Context.** Context is how the framework decides what the agent should know before acting:
documents, code, history, architectural decisions, local rules and collected evidence. The recent
literature on Spec Kit Agents shows that agents can go “blind to context” in large repositories,
and that probing and validation hooks reduce architectural violations and API hallucinations [27].
Each framework solves this in its own way. BMAD builds context progressively across phases [4];
Reversa extracts it from the legacy and labels it by confidence [19]; GSD treats context assembly
as an explicit engineering task, deciding what the agent reads and in what order before acting

[12].
**Roles.** Roles define specialization, authority and behavioral expectation. Multi-agent frameworks
usually divide the work among personas: analyst, product manager, architect, developer, QA,
reviewer. This division reduces prompt ambiguity and creates output expectations. BMAD is the
most explicit case in the set, with default agents for analysis, product, architecture, development,
UX and technical writing [4]. Spec Kitty distributes the work into packages isolated by worktrees,
with review and acceptance before the merge, and so inserts execution and control roles into
the flow [24]. The idea is not new: ChatDev and other multi-agent works already explored role
decomposition before these frameworks [25].
**Execution.** Execution says whether the framework only guides or also triggers tools, edits
code, runs tests and touches interfaces. In modern agentic tools, this dimension is central:
the agent does not recommend, it changes the environment. SWE-agent showed the weight of
agent-computer interfaces in real software engineering tasks [30]; SWE-bench consolidated a
benchmark on real GitHub issues [15]. Among the support frameworks, Spec Kitty goes further:
it isolates execution in git worktrees and lets agents implement work packages in a controlled
way before review and merge [24].
**Validation.** Validation gathers the mechanisms that check whether what was produced is
correct, complete and aligned with the context: checklists, automated tests, human review,
evidence artifacts, screenshots, browser recordings, findings reports and readiness gates. Spec


8

Kit brings analysis and checklist commands; BMAD, PRD review, readiness checks and code
review; Reversa makes confidence and gaps explicit; Spec Kitty places review and acceptance
before the merge [10, 4, 19, 24]. This dimension is critical because the agent can produce a
plausible result without real adherence to the system. Execution and validation can co-activate
over the same mechanism: Spec Kitty’s worktrees isolate the implementation (execution), while
requiring review and acceptance before the merge is validation. We treat the six dimensions as
complementary reading lenses, not as disjoint partitions; therefore the same feature may score in
more than one dimension.
**Portability.** Portability says whether the framework depends on a specific vendor, IDE, model
or format. Spec Kit declares compatibility with several agents and integrations, which makes it
a relatively portable layer over code assistants [11]. OpenSpec announces support for dozens of
code assistants and is even more portable because of its low overhead [8]. BMAD also aims at
installation in different AI-assisted tools [5], and Reversa emphasizes support for multiple coding
engines [19]. On the other side, GSD is strongly coupled to a specific agent, which reduces its
portability [12]; and Spec Kitty, although multi-agent, depends on its own repository conventions
and on git worktrees [24].


Table 4: Dimensions of the proposed taxonomy.


**Dimension** **Guiding** **question** **Observable** **indicators**



Specification How does intention become a work
contract?



Specification How does intention become a work Specs, PRDs, plans, stories, tasks,
contract? acceptance criteria

Context How does the agent know what is Repository, docs, hooks, rules,
relevant? memory, evidence, gaps



Context How does the agent know what is Repository, docs, hooks, rules,
relevant? memory, evidence, gaps

Roles Who decides, who implements and Personas, agents, skills,
who reviews? responsibilities, authority



Roles Who decides, who implements and Personas, agents, skills,
who reviews? responsibilities, authority

Execution Does the framework act on the Code editing, commands,
environment or only guide? browser, terminal, IDE



Execution Does the framework act on the Code editing, commands, tests,
environment or only guide? browser, terminal, IDE

Validation How are errors detected before Tests, checklists, gates, artifacts,
becoming deliverables? human review, confidence



Validation How are errors detected before Tests, checklists, gates, artifacts,
becoming deliverables? human review, confidence

Portability Does the process survive outside Multiple integrations, open
one tool? lock-in, local installation



Multiple integrations, open formats,
lock-in, local installation
