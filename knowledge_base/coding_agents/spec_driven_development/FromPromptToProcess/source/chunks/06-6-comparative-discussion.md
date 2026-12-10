# **6 Comparative Discussion**

### **6 Comparative Discussion**


The comparison of the six frameworks reveals a convergence in mechanisms: having some process
is a precondition for inclusion in the sample (Section 2), but the frameworks converge in how
they structure it, replacing loose interactions with persistent artifacts, work contracts and review
points. But they start from different problems. Spec Kit makes the specification the primary unit;
OpenSpec seeks the same with minimal overhead; BMAD organizes the product and engineering
cycle by roles; GSD treats context assembly as explicit engineering over the agent; Spec Kitty
inserts isolation by worktrees and review points into the SDD flow; Reversa recovers context and
contract from existing systems. Table 5 synthesizes the focus, the dominant strength and the
dominant risk of each one.
**Dimensional** **assessment** **by** **rubric.** To turn the taxonomy into an instrument replicable
from explicit criteria, and not merely a descriptive vocabulary, we assign each framework a level
per dimension according to a three-point rubric anchored in the observable indicators of Table 4:
0 when the dimension is absent or incipient, 1 when it is partial, and 2 when it is strong or
central to the design of the framework. The scoring (Table 6) derives from the characterization


11

Table 5: Synthetic comparison of the six analyzed frameworks.


**Framework** **Main** **focus** **Dominant** **strength** **Dominant** **risk**



GitHub Spec Spec-Driven Specification as source Drift between artifacts
Kit Development with code of truth and portability and implementation if

agents validation is weak

OpenSpec Lightweight SDD and Low overhead and Lower process coverage
unified specification broad compatibility in complex scenarios



GitHub Spec
Kit



Spec-Driven
Development with code
agents



Specification as source
of truth and portability



OpenSpec Lightweight SDD and Low overhead and Lower process coverage
unified specification broad compatibility in complex scenarios

BMAD Method Agile development Roles and progressive Process cost and need
driven by agents and context flow for usage discipline
artifacts



Low overhead and
broad compatibility



Roles and progressive
context flow



Process cost and need
for usage discipline



Get Shit Done
(GSD)



Get Shit Done Context engineering Context assembly as an Coupling to a specific
(GSD) and meta-prompting explicit task agent and low

over the agent portability

Spec Kitty SDD with isolation by Human control points Still modest traction
worktrees and review before the merge and maturity



Context engineering
and meta-prompting
over the agent



Context assembly as an
explicit task



Spec Kitty SDD with isolation by Human control points Still modest traction
worktrees and review before the merge and maturity

Reversa Reverse documentation Recovery of context, Still limited empirical
and operational confidence and gaps generalization
specification of legacy



Human control points
before the merge



Recovery of context,
confidence and gaps



Still limited empirical
generalization



in Section 5 and expresses the authors’ judgement from the official documentation, not an
independent empirical measurement (see limitations in Section 2).


Table 6: Dimensional assessment by the rubric (0 = absent or incipient; 1 = partial; 2 = strong
or central). Scores assigned by the authors from each framework’s ofcial documentation.


**Framework** **Spec.** **Ctx.** **Roles** **Exec.** **Valid.** **Port.** **Total**


GitHub Spec Kit 2 1 1 1 1 2 8
OpenSpec 2 1 0 1 0 2 6
BMAD Method 2 2 2 1 2 1 10
Get Shit Done 1 2 0 1 0 0 4
(GSD)

Spec Kitty 2 1 1 2 2 1 9
Reversa 2 2 0 0 1 1 6


**Finding:** **no** **framework** **strongly** **covers** **all** **six** **dimensions.** Table 6 reveals a structural
trade-off. Specification is the most saturated dimension, with almost all frameworks scoring
2, and it works as the common denominator of the field. Roles and validation are the most
polarized: BMAD and Spec Kitty treat them as central, while OpenSpec, GSD and Reversa
leave them weak. The most informative pattern opposes process depth and portability. The
most portable frameworks (Spec Kit and OpenSpec, both 2 in portability) sacrifice roles and
validation; the one with the deepest process (BMAD, 10 out of 12) reduces portability and
execution; and the one most focused on context (GSD) zeroes roles, validation and portability.
Reversa is the only one to address the inverse direction, from legacy to specification, but it is
narrow in roles and execution. No framework scores 2 across all six dimensions. This suggests
that complete process coverage and portability across agents remain objectives in tension, not
properties that current tools already reconcile. In direct answer to RQ1, the dimensions that
most discriminate the frameworks are roles and validation, the most polarized in the set, while
specification, being nearly universal, distinguishes little.
**Out-of-sample** **application:** **Spec-Flow.** To verify that the taxonomy operates as an


12

instrument beyond the selected set, we apply it to a framework deliberately excluded from the
sample for low traction (Section 2): Spec-Flow, a Spec-Driven Development toolkit for Claude
Code with about 85 stars [20]. According to the official documentation, Spec-Flow scores strong
in five dimensions: specification (the spec, plan, tasks, implement, optimize, ship flow), context
(persistent domain memory on disk with auto-compaction), roles (specialized backend, frontend

and database agents), execution (test-driven development and integration with git worktrees) and
validation (tiered quality gates, multi-agent voting and performance, security and coverage scans);
portability is partial, since the primary focus is Claude Code, with an extension for the Gemini
CLI. Its profile (2, 2, 2, 2, 2, 1; total 11) is the most complete among all the analyzed cases,
despite having the lowest traction. The contrast reinforces two points. The taxonomy generalizes
to frameworks outside the sample. And adoption (stars) and process completeness are orthogonal
dimensions, which confirms the limitation of using traction as a proxy for maturity. From this
follows a methodological consequence we assume: the traction filter selects by adoption and
relevance, not by process completeness; the object set is therefore the most adopted frameworks,
not the most complete ones according to the instrument.
**From** **prompt** **to** **contract.** The first pattern is the conversion of the prompt into a contract.
In mature frameworks, the initial instruction is only the starting point. The real work begins
when this instruction becomes a PRD, specification, plan, story, task, architecture or checklist.
This transformation creates review points and reduces ambiguity. Spec Kit, OpenSpec and Spec
Kitty are variations of the same movement of treating the specification as a central artifact, with
different levels of overhead; Reversa is the complementary extreme, recovering specifications from
existing systems instead of creating them for future development.
**Context** **as** **an** **engineering** **asset.** The second pattern is to treat context as an engineering
asset. In real projects, the agent needs to know more than the immediate task. It needs to
know domain invariants, architectural constraints, code conventions, decision history and legacy
behavior. The absence of this context produces functional hallucinations: code that compiles,
but violates implicit contracts [27]. GSD elevates this dimension to the center of the framework;
Reversa anchors it in the legacy; BMAD builds it progressively across phases. Frameworks that
create, preserve and validate context tend to be more solid than tools centered only on the
model’s capability.
**Validation** **beyond** **the** **final** **test.** The third pattern is intermediate validation. Final tests
remain important, but they are not enough to evaluate agentic processes. An agent may pass the
tests and, at the same time, improperly alter the architecture, remove a business constraint or
ignore a product decision. BMAD and Spec Kit introduce checklists and gates; Spec Kitty places
review and acceptance before the merge, with work isolated by worktrees; Reversa introduces
confidence and gaps. Future evaluation must measure not only whether the final answer works,
but whether the path to it was auditable.
**Autonomy** **with** **governance.** The fourth pattern is the tension between autonomy and
governance. Letting the agent execute long, parallel and multi-tool tasks increases potential
productivity, but also expands the risk surface: destructive commands, leakage of secrets,
unintended changes, dependence on extensions and difficulty of assigning responsibility. The
relevant question is not whether agents can execute, but under which policies, with which
permissions and with which evidence [26]. Frameworks that insert human review points, such as
Spec Kitty and BMAD, give partial answers to this tension.
**Ecosystems** **and** **agent** **supply** **chains.** The fifth pattern is the emergence of a supply chain
of commands, skills, templates and workflows. Installable community frameworks, such as GSD
and Spec Kitty, illustrate the movement: just like software packages, command kits and agent
conventions accelerate development, but carry supply chain risk. An instruction or skill can
lead an agent to execute insecure commands, collect sensitive context or adopt low-quality
patterns. The maintenance volatility of GSD, with an organization migration [12], reinforces the
point. Future frameworks should incorporate signing, verifiable manifests, permission scoping,


13

provenance review and audit of updates.
