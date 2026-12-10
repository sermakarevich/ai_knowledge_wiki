[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Comparative Discussion
**In one sentence:** The six frameworks converge on replacing loose interaction with persistent artifacts, work contracts and review points, yet no framework strongly covers all six dimensions, revealing a structural trade-off between process depth and portability.
## Key points
- All six frameworks converge on structuring process through persistent artifacts, work contracts and review points, but start from different problems (specification, roles, context assembly, isolation, or legacy recovery).
- Dimensional scoring uses a three-point rubric anchored in Table 4 indicators: 0 = absent or incipient, 1 = partial, 2 = strong or central, assigned from official documentation, not independent empirical measurement.
- Specification is the most saturated dimension (almost all score 2) and acts as the common denominator, while roles and validation are the most polarized and most discriminate the frameworks in answer to RQ1.
- The most informative pattern opposes process depth and portability: Spec Kit and OpenSpec score 2 in portability but sacrifice roles and validation; BMAD scores 10/12 with deepest process but reduced portability; GSD (total 4) zeroes roles, validation and portability.
- Out-of-sample Spec-Flow (about 85 stars, excluded for low traction) scores (2, 2, 2, 2, 2, 1; total 11), the most complete profile, showing the taxonomy generalizes and that adoption (stars) and process completeness are orthogonal.
- Mature frameworks convert the initial prompt into a contract artifact (PRD, specification, plan, story, task, architecture, checklist), creating review points and reducing ambiguity; Reversa is the complementary extreme, recovering specifications from existing systems.
- Validation must go beyond the final test to audit the path: BMAD and Spec Kit use checklists and gates, Spec Kitty places review and acceptance before the merge with worktree isolation, and Reversa introduces confidence and gaps.
---
## Convergence and starting problems
**Covers:** Section 6, convergence; Table 5

Having some process is a precondition for inclusion in the sample (Section 2), but the frameworks converge in how they structure it, replacing loose interactions with persistent artifacts, work contracts and review points.

Different starting problems:

- Spec Kit makes the specification the primary unit; OpenSpec seeks the same with minimal overhead.
- BMAD organizes the product and engineering cycle by roles.
- GSD treats context assembly as explicit engineering over the agent.
- Spec Kitty inserts isolation by worktrees and review points into the SDD flow.
- Reversa recovers context and contract from existing systems.

Table 5 synthesizes the focus, the dominant strength and the dominant risk of each one:

| Framework | Main focus | Dominant strength | Dominant risk |
| --- | --- | --- | --- |
| GitHub Spec Kit | Spec-Driven Development with code agents | Specification as source of truth and portability | Drift between artifacts and implementation if validation is weak |
| OpenSpec | Lightweight SDD and unified specification | Low overhead and broad compatibility | Lower process coverage in complex scenarios |
| BMAD Method | Agile development driven by agents and artifacts | Roles and progressive context flow | Process cost and need for usage discipline |
| Get Shit Done (GSD) | Context engineering and meta-prompting over the agent | Context assembly as an explicit task | Coupling to a specific agent and low portability |
| Spec Kitty | SDD with isolation by worktrees and review | Human control points before the merge | Still modest traction and maturity |
| Reversa | Reverse documentation and operational specification of legacy | Recovery of context, confidence and gaps | Still limited empirical generalization |

## Dimensional assessment by rubric
**Covers:** Section 6, rubric scoring; Table 6; Finding: no framework strongly covers all six dimensions

> "To turn the taxonomy into an instrument replicable from explicit criteria, and not merely a descriptive vocabulary, we assign each framework a level per dimension according to a three-point rubric anchored in the observable indicators of Table 4: 0 when the dimension is absent or incipient, 1 when it is partial, and 2 when it is strong or central to the design of the framework."

The scoring (Table 6) derives from the characterization in Section 5 and expresses the authors' judgement from the official documentation, not an independent empirical measurement (see limitations in Section 2).

Table 6: Dimensional assessment by the rubric (0 = absent or incipient; 1 = partial; 2 = strong or central). Scores assigned by the authors from each framework's official documentation.

| Framework | Spec. | Ctx. | Roles | Exec. | Valid. | Port. | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GitHub Spec Kit | 2 | 1 | 1 | 1 | 1 | 2 | 8 |
| OpenSpec | 2 | 1 | 0 | 1 | 0 | 2 | 6 |
| BMAD Method | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| Get Shit Done (GSD) | 1 | 2 | 0 | 1 | 0 | 0 | 4 |
| Spec Kitty | 2 | 1 | 1 | 2 | 2 | 1 | 9 |
| Reversa | 2 | 2 | 0 | 0 | 1 | 1 | 6 |

Finding — no framework strongly covers all six dimensions:

- Specification is the most saturated dimension, with almost all frameworks scoring 2, and works as the common denominator of the field.
- Roles and validation are the most polarized: BMAD and Spec Kitty treat them as central, while OpenSpec, GSD and Reversa leave them weak.
- Most portable frameworks (Spec Kit and OpenSpec, both 2 in portability) sacrifice roles and validation; the one with the deepest process (BMAD, 10 out of 12) reduces portability and execution; the one most focused on context (GSD) zeroes roles, validation and portability.
- Reversa is the only one to address the inverse direction, from legacy to specification, but it is narrow in roles and execution.
- No framework scores 2 across all six dimensions, suggesting complete process coverage and portability across agents remain objectives in tension.
- In direct answer to RQ1, roles and validation most discriminate the frameworks, while specification, being nearly universal, distinguishes little.

## Out-of-sample application: Spec-Flow
**Covers:** Section 6, Spec-Flow out-of-sample test

To verify that the taxonomy operates as an instrument beyond the selected set, it is applied to a framework deliberately excluded from the sample for low traction (Section 2): Spec-Flow, a Spec-Driven Development toolkit for Claude Code with about 85 stars.

According to the official documentation, Spec-Flow scores strong in five dimensions:

- Specification: the spec, plan, tasks, implement, optimize, ship flow.
- Context: persistent domain memory on disk with auto-compaction.
- Roles: specialized backend, frontend and database agents.
- Execution: test-driven development and integration with git worktrees.
- Validation: tiered quality gates, multi-agent voting and performance, security and coverage scans.
- Portability is partial, since the primary focus is Claude Code, with an extension for the Gemini CLI.

Its profile (2, 2, 2, 2, 2, 1; total 11) is the most complete among all the analyzed cases, despite having the lowest traction. The contrast reinforces two points: the taxonomy generalizes to frameworks outside the sample, and adoption (stars) and process completeness are orthogonal dimensions, confirming the limitation of using traction as a proxy for maturity.

Methodological consequence assumed: the traction filter selects by adoption and relevance, not by process completeness; the object set is therefore the most adopted frameworks, not the most complete ones according to the instrument.

## From prompt to contract
**Covers:** Section 6, pattern 1

> "In mature frameworks, the initial instruction is only the starting point. The real work begins when this instruction becomes a PRD, specification, plan, story, task, architecture or checklist."

This transformation creates review points and reduces ambiguity. Spec Kit, OpenSpec and Spec Kitty are variations of the same movement of treating the specification as a central artifact, with different levels of overhead; Reversa is the complementary extreme, recovering specifications from existing systems instead of creating them for future development.

## Context as an engineering asset
**Covers:** Section 6, pattern 2

In real projects, the agent needs to know more than the immediate task: domain invariants, architectural constraints, code conventions, decision history and legacy behavior. The absence of this context produces functional hallucinations: code that compiles, but violates implicit contracts.

- GSD elevates this dimension to the center of the framework.
- Reversa anchors it in the legacy.
- BMAD builds it progressively across phases.
- Frameworks that create, preserve and validate context tend to be more solid than tools centered only on the model's capability.

## Validation beyond the final test
**Covers:** Section 6, pattern 3

Final tests remain important, but they are not enough to evaluate agentic processes: an agent may pass the tests and, at the same time, improperly alter the architecture, remove a business constraint or ignore a product decision.

- BMAD and Spec Kit introduce checklists and gates.
- Spec Kitty places review and acceptance before the merge, with work isolated by worktrees.
- Reversa introduces confidence and gaps.
- Future evaluation must measure not only whether the final answer works, but whether the path to it was auditable.

## Autonomy with governance
**Covers:** Section 6, pattern 4

Letting the agent execute long, parallel and multi-tool tasks increases potential productivity, but also expands the risk surface: destructive commands, leakage of secrets, unintended changes, dependence on extensions and difficulty of assigning responsibility. The relevant question is not whether agents can execute, but under which policies, with which permissions and with which evidence. Frameworks that insert human review points, such as Spec Kitty and BMAD, give partial answers to this tension.

## Ecosystems and agent supply chains
**Covers:** Section 6, pattern 5

Installable community frameworks, such as GSD and Spec Kitty, illustrate the movement: just like software packages, command kits and agent conventions accelerate development, but carry supply chain risk. An instruction or skill can lead an agent to execute insecure commands, collect sensitive context or adopt low-quality patterns. The maintenance volatility of GSD, with an organization migration, reinforces the point. Future frameworks should incorporate signing, verifiable manifests, permission scoping, provenance review and audit of updates.
