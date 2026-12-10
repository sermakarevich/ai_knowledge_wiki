> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents — Intermediate

## The problem

Modern coding assistants no longer behave like autocomplete that fills in the next few lines.

They run as autonomous sessions over the whole repository: they receive an objective, make a plan,
edit files, run commands and tests, read the results, and iterate until the task looks done.

That autonomy is powerful, but the agent alone does not guarantee an engineering process.

Without written specifications, recorded decisions, preserved context, defined responsibilities,
and explicit validation, a long session reproduces the failures of single prompts at a larger scale:
context gets lost, decisions leave no trace, and the resulting changes are hard to review or maintain.

Existing literature does not solve the comparison problem this creates for a working engineer.

Academic surveys classify agents by life-cycle task or by internal cognitive components such as
perception, memory, action, and reasoning, while practitioner guides compare spec-driven tools
by market criteria such as ease of installation and setup complexity.

Neither lens answers the practical question, which is not which model writes better code but which
process lets humans and agents jointly keep context, traceability, and control over changes.

The difficulty is that the candidates differ in kind as well as in starting point.

Some are full spec-driven methodologies, some are lightweight change-proposal layers, some are
agile role ecosystems, some are context-engineering layers over one particular agent, some isolate
work in version-control worktrees, and one recovers specifications from legacy code rather than
writing specifications for greenfield work.

Counting agents, commands, or repository stars cannot capture what function each mechanism plays
in specification, grounding, coordination, execution, checking, and reuse.

## Main ideas

1. **Process taxonomy with six complementary dimensions.** The paper organizes every support
framework by specification, meaning how intention becomes a work contract; context, meaning how
the agent learns what is relevant; roles, meaning who decides, implements, and reviews; execution,
meaning whether the framework only guides or also acts on the environment; validation, meaning how
errors are caught before becoming deliverables; and portability, meaning whether the process
survives outside one particular tool. The six lenses are deliberately complementary rather than
disjoint partitions, so one mechanism such as isolated worktrees can count for both execution
and validation at once. Portability is treated as a first-class engineering property, not as an
installation detail, which distinguishes this taxonomy from product comparisons.

2. **Replicable three-level scoring rubric.** Each framework is rated on every dimension as absent
or incipient at the bottom level, partial at the middle level, or strong and central at the top
level of the zero-to-two scale, using observable indicators such as specs, plans, stories, tasks,
acceptance criteria, repository evidence, hooks, rules, memory, personas, code edits, tests, gates,
human review, confidence labels, integrations, and open formats. Scores are assigned from official
documentation, so another reader can repeat the procedure from the same explicit criteria. The paper
is candid that the ratings express author judgement from documents rather than independent
measurement, with a single rater and no reported inter-rater reliability.

3. **Directed comparison with functional and traction filters.** Instead of claiming an exhaustive
systematic review, the study fixes its unit of analysis first: a candidate counts only when it
supports the development cycle beyond pointwise generation, is used by a developer who already
operates an agent, is not itself the agent or a closed platform, and is not a general agent-building
library. Agents and runtimes, closed integrated environments, and agent-construction libraries are
therefore explicitly out of scope. The surviving candidates must also clear an adoption floor of at
least one thousand stars plus a recent push within the last half year, measured through the code
hosting application programming interface in a late-May snapshot. That funnel yields half a dozen
core frameworks, with inactive and low-traction candidates recorded as excluded and one
low-traction case retained as an out-of-sample generality test.

4. **Joint coverage of greenfield specification and legacy recovery.** The comparison spans full
spec-driven development, lightweight unified-specification development, agent-driven agile planning,
context engineering over the agent, and worktree isolation with review, alongside reverse
documentation engineering that converts legacy systems into operational specifications with
traceability, confidence, and gap labels. The claimed novelty is comparing all of these by the same
process lens while covering cross-agent portability, the usually omitted legacy-to-specification
direction, and an auditable selection rule. Prior reviews cover agents, life cycles, or greenfield
tools in isolation, but none is said to meet all four of those criteria together.

## How it works

Think of the taxonomy as a checklist you apply to any framework before trusting it on a real repository.

First you ask how intention becomes a contract. At the weak extreme the specification is just a prompt;
at the strong extreme it is a versioned set of requirements, acceptance criteria, plans, tasks,
architecture, and policies. One toolkit operationalizes this as a constitution followed by
specification, plan, tasks, and implementation commands, with optional clarification, analysis, and
checklist steps. An agile-style method instead builds progressive artifacts from product brief through
requirements and architecture to epics, stories, and code review, so the implementation agent never
works from a short instruction alone. The legacy-recovery framework reverses the arrow: it starts
from existing code and extracts an operational specification, explicitly labeling what is confident,
what is uncertain, and what is missing, because agents otherwise fill gaps with plausible invention.

Next you ask what the agent is allowed to know. The paper stresses that agents go blind to context
in large repositories, producing code that compiles yet violates implicit architectural contracts or
invents nonexistent interfaces. Different frameworks distribute the remedy differently: progressive
context built phase by phase, evidence extracted from legacy with confidence labels, context assembly
treated as an explicit engineering task that decides what the agent reads and in which order, and
grounding hooks that probe and validate repository facts during the flow.

Then you ask who does what, what actually changes in the environment, how mistakes are caught, and
whether any of this survives a tool switch. Roles range from fully articulated personas for analysis,
product, architecture, development, user experience, and documentation down to no explicit roles at
all. Execution ranges from guidance-only documents to flows that edit code, run tests, drive
browsers and terminals, and isolate work packages in separate worktrees before merge. Validation
ranges from absent to layered checklists, readiness gates, pre-merge review and acceptance, evidence
artifacts, screenshots, recordings, findings reports, and confidence labels. Portability ranges from
support for dozens of assistants and multiple engines down to strong coupling to one particular
agent or to one repository convention.

## Evidence

Evidence in this paper means documented profiles scored on the shared rubric, not controlled trials,
so every figure below is author judgement from official documentation stated against its scale or
against the other frameworks in the set.

Specification is the most saturated of the six dimensions on the zero-to-two rubric, with nearly
every framework at level two on the zero-to-two scale, which makes specification the common
denominator that least discriminates among the half dozen core cases.

Roles and validation are the most polarized of the six dimensions on the same zero-to-two rubric,
with top-level versus bottom-level scores separating the deepest-process frameworks from the lean
and context-centered ones, so those two dimensions most discriminate the set in answer to the first
research question.

Dimensional totals on the twelve-point maximum, meaning six dimensions times two points each, are
ten of twelve possible points for the agile role-based method compared with nine of twelve for the
worktree-isolation toolkit, eight of twelve for the full spec-driven toolkit, six of twelve each
for the lightweight unified-specification framework and the legacy-recovery framework, and four of
twelve for the context-engineering layer, with no framework at twelve of twelve and therefore none
strong on all six dimensions.

The most informative pattern is the opposition between process depth and cross-tool portability.

The two frameworks at level two on portability on the zero-to-two scale, namely the full spec-driven
toolkit and the lightweight specification framework, trade away roles and validation against the
deeper role-based method, while the deepest-process method at ten of twelve total points accepts
reduced portability and execution against the more portable pair, and the most context-centered
layer totals only four of twelve with bottom-level scores on roles, validation, and portability
against every other member of the half dozen.

The legacy-recovery framework totals six of twelve compared with ten of twelve for the deepest
greenfield method, reflecting its narrow scope on roles and execution against its distinctive
strength in context and specification from existing systems.

The out-of-sample toolkit excluded for low traction totals eleven of twelve compared with ten of
twelve for the best-scoring included framework, built from level two on five dimensions plus level
one on portability on the zero-to-two scale against a profile of only about eight dozen stars
compared with more than one hundred thousand stars for the most-starred included toolkit.

That contrast is the paper's evidence that the taxonomy generalizes beyond the selected set and
that adoption measured in stars is orthogonal to process completeness measured in rubric points.

Traction itself, measured as stars plus recent activity in the late-May snapshot against the floor
of one thousand stars plus one push in the prior half year, ranges from about one hundred six
thousand stars for the most-starred toolkit compared with about sixty-three thousand for the
context layer, about fifty-one thousand for the lightweight specification framework, about
forty-eight thousand for the agile method, and threshold cases of about one thousand two hundred
seventy and about one thousand one hundred stars for the worktree toolkit and the legacy framework
against excluded cases of about three dozen stars for a commercial entry, about eight dozen stars
for the out-of-sample toolkit, and about three thousand seven hundred stars excluded for inactivity
since the prior autumn despite clearing the star floor.

Confidence in these sources is explicitly limited: none of the high-traction frameworks has
independent academic evaluation against the preprint-plus-framework status of the legacy case, and
the dimensional scoring rests on a single rater with no second coder against the standard of
reported inter-rater reliability, so the paper presents the table as a replicable instrument rather
than a validated measurement.

## How to apply it

Use the six questions as a selection and risk checklist before adopting any agent framework on a team.

If your bottleneck is ambiguous intent, require a specification-as-contract flow with reviewable
intermediate artifacts, and prefer the fuller phase cycle for complex work against the lean
single-specification flow for small pointwise changes.

If your bottleneck is grounding in a large or legacy codebase, treat context assembly as engineered
work: check which repository evidence the agent must cite, how architectural constraints are
preserved, and whether uncertainty is labeled with confidence and gaps rather than hidden.

If your bottleneck is coordination, adopt explicit roles and phase gates, but budget for process
cost and usage discipline, since the deepest role decomposition helps quality against added
coordination overhead that only longitudinal use can confirm.

If your bottleneck is safe autonomy, insist on isolation plus pre-merge review and acceptance,
scoped permissions for commands, files, secrets, and network, and an audit trail of intermediate
artifacts, because final tests alone do not catch architectural violations or removed business
constraints.

If your bottleneck is vendor freedom, test portability directly by moving the same workflow across
assistants, models, and environments, and discount star counts as proxies for completeness, since
the most-starred frameworks in this study are not the most complete on the rubric.

Finally, instrument the whole cycle rather than only the final patch: track specification
completeness, consistency between artifacts, corrections per phase, stability of decisions, review
burden, grounding accuracy, gate effectiveness before merge, drift between specifications and code,
and week-over-week productivity, defects, onboarding, cost, incidents, and maintenance, so the team
can tell novelty gains apart from structural gains.
