> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents — Intermediate

## The problem

Legacy systems carry years of accumulated business rules, architectural choices, operational exceptions,
data conventions, and usage flows, yet much of that knowledge was never written down as an explicit specification for future work.

Some of the knowledge is visible in function names, queries, validations, comments, and configuration files,
while the rest stays implicit in implementation patterns, change history, actual use, and the tacit memory of the people who maintained the system over time.

Any attempt to modify, modernize, replatform, or translate such a system must therefore reconstruct what the system does,
why it does it, and which behaviors must not be broken, with some honest degree of confidence attached to each reconstructed claim.

Language-model coding agents make this gap more urgent, because they depend on
reliable context, correctness criteria, and behavioral contracts before they can
change real systems with lower risk and predictable results.

Without that systematic bridge, agent-assisted maintenance tends to operate on
incomplete context with hidden uncertainty, where a fluent but wrong statement
about legacy behavior looks exactly like a verified fact to the next agent.

Existing techniques cover only parts of the difficulty, which is why working
engineers cannot simply reuse them as a complete answer for agent-led work.

Classical reverse engineering recovers structure for human engineers, while repository-level documentation work produces explanations
that read well but are not automatically safe for agents to execute against without further checks.

Requirements-generation work usually starts from already available requirements or comments rather than from implicit code,
while downstream agent systems assume tasks and correctness criteria are already defined before coding begins.

Reversa is positioned as the missing earlier layer that treats context recovery as a proper engineering stage,
producing traceable contracts with explicit uncertainty before maintenance, migration, or evolution is delegated to agents.

## Main ideas

1. **Reverse documentation engineering as an operational contract layer:** the paper defines reverse documentation engineering as deriving documentation and operational specifications from an existing system so behavior, architecture, domain rules, gaps, and confidence levels all become explicit for later action. The wording is deliberate, separating documentary contracts that guide agents from classical recovery of code or architecture, and the output is meant to be acted on rather than merely read, with traceability, confidence marks, and open gaps attached to the claims that matter for preservation and reimplementation.

2. **Multi-agent Discovery pipeline with separated auditable roles:** instead of asking one agent to read a repository and write final documentation in a single pass, a central orchestrator coordinates specialized roles with explicit inputs and outputs across mapping, analysis, extraction, synthesis, writing, and review. Scouting maps surface and entry points, deep analysis classifies modules, detection extracts rules and exceptions, synthesis builds architecture and impact, writing converts findings into unit-level requirements and tasks, and review rechecks fragile claims, so an incorrect claim can be traced back to the stage that introduced it rather than hiding inside one long opaque generation.

3. **Confidence, gap, and traceability model against false certainty:** every important claim is classified as confirmed by direct evidence in code or a verifiable artifact, inferred from recurring patterns and names without full certainty, or left as an explicit gap that needs human validation before use. The writer must attach evidence references and omit lines without sufficient basis, while the reviewer returns to the original code, reclassifies fragile items, and consolidates questions, gaps, confidence reports, and traceability matrices, because incorrect documentation can actively harm model understanding whereas honestly missing documentation does not cause the same kind of harm.

4. **Portable CLI architecture with manifest-based preservation:** the framework ships as a JavaScript command-line package installed through the package runner, detecting many popular coding-agent engines and copying skills, instructions, references, templates, and entry files into each engine location without taking over the legacy project itself. Project state concentrates in a dedicated state directory with configuration, plans, templates, scripts, and metadata, while a hash manifest records installed files as intact, modified, or missing, so updates preserve user-modified files and uninstall avoids deleting foreign or locally changed content while artifacts accumulate in a separate output folder.

5. **Five-stage evaluation protocol with coverage, traceability, confidence, utility, and cost metrics:** the paper defines how to judge whether generated specifications are traceable, reliable, and potentially useful for agent-assisted work, from recording initial project state through installation, discovery, confidence and gap review, and human plus downstream-agent evaluation. Candidate metrics cover file and unit reach, evidence density, confidence distribution, blocking gaps, expert precision, and agent utility, supplemented by operational cost recording for time, interactions, questions, artifact size, and review effort, with comparison against single-prompt documentation, agent work without specifications, and conventional documentation or static analysis by utility and traceability rather than by sheer text volume.

## How it works

The legacy system is treated as the primary source of evidence, and the Discovery team transforms that evidence
into artifacts through a staged flow from inventory to reviewed specification rather than through one free-form summary of the whole repository.

Scouting begins by mapping the project surface, stack, dependencies, and entry points into an initial inventory
with evidence-backed signals about what exists and where the important behavior is likely to live for later stages.

Deep module analysis then classifies technical facts inside each unit, while parallel rule extraction recovers business rules,
states, permissions, and implicit exceptions that are easy to miss when reading only file by file.

Architectural synthesis follows, connecting components, dependencies, data, and impact across the system
so later specifications understand cross-cutting flows instead of describing each module as if it stood alone without neighbors.

The writer converts that extracted knowledge into unit-level requirements, design notes, and reimplementation tasks
with evidence references and traceability links, deliberately omitting lines where the basis is too thin to support a responsible claim for an agent to build upon.

The reviewer rereads the specifications against the original code, rechecks fragile claims, reclassifies confidence levels,
and consolidates open questions, remaining gaps, and confidence reports alongside code-to-specification and specification-impact matrices at fuller documentation levels.

Migration then consumes those reviewed artifacts to plan modernization, record paradigm and topology decisions,
map strategy and risks, design target architecture and data models, and produce parity specifications with executable scenarios and coding handoffs that structure the reconstruction sequence.

A further evolution loop carries new feature intent back through requirements, planning, consistency audit against existing specifications, and implementation guidance, so reverse documentation remains a maintained operational artifact for regression checks and contract updates rather than a static report frozen after one migration pass.

## Evidence

The exploratory case study applies the full protocol to a small educational cash-machine system written in an older procedural language with a keyboard helper and file-based persistence, starting from no automated tests and no container setup, so the jump from zero executable checks to a scenario suite is itself part of the observed result.

Discovery classified hundreds of claims in active scope, with four hundred ninety confirmed claims out of five hundred seventeen total claims, compared with twenty-four inferred claims and three claim-level gaps in the same total.

That split yields an internal confidence index near ninety-seven percent, computed under confirmed equals full weight compared with inferred equals half weight, explicitly presented as the pipeline own classification rather than as externally audited factual precision against independent review.

Per-module indices stay in a narrow band, from around ninety-six percent for the lowest-scoring utility and statement areas compared with around ninety-eight percent for the highest-scoring menu, account, and keyboard areas, showing that uncertainty is spread rather than concentrated in one failed unit.

Beyond claim-level uncertainty, the process registered ten project-level gaps in total, split into three critical gaps compared with three moderate gaps, two cosmetic gaps, and two out-of-scope gaps, rather than reporting a single gap count.

Human triage then resolved five of those ten gaps by documented decision, compared with three gaps kept as residual risks and two gaps excluded from parity scope, making the treatment of uncertainty itself an auditable outcome.

The most practice-relevant bridge is the move from no prior automated tests to fifty-three executable parity scenarios in the new system, compared with zero scenarios before Discovery, spread across login, balance, withdrawal, deposit, transfer, statement, formatting, and keyboard masking behavior.

Reconstruction progress at inventory time reached nine completed tasks out of eleven planned tasks, compared with one Docker parity task still in progress and one cutover and final-validation stage still pending, so parity execution and cutover cannot yet support claims about final migration success.

Scope discipline is also visible in module selection, with five modules kept in active parity scope compared with two components explicitly excluded as out of scope, one as a technical operation outside the cash-machine domain and one as a specification without corresponding implementation.

The paper therefore frames only three preliminary observations against that partial baseline: a test-less system decomposed into verifiable artifacts, confirmed behavior separated from inference and absence of evidence, and reverse documentation reused for plans and executable scenarios, with no controlled comparison, no production use, no measurement of expert precision, and no controlled measurement of agent utility to support generalization.

## How to apply it

Start from a legacy system where behavior matters more than prose, and run the Discovery flow before assigning migration or maintenance work to coding agents,
so the agents inherit contracts with evidence instead of folklore.

Install the command-line package into a copy of the project, select only the agent teams and engines the team actually uses,
and keep the generated state and output folders under version control apart from legacy sources.

Read confidence and gap reports first rather than last, route inferred claims and blocking gaps to the engineers or stakeholders who can validate them,
and record each decision so later traceability shows what was confirmed, what stayed uncertain, and what was deliberately left out of parity scope.

Use traceability matrices to scope each work item, attach parity scenarios to the corresponding requirements before writing replacement code, and keep parallel-run or comparison checks where behavior must not silently change during migration.

Treat the specification as a maintained contract through later changes, rerunning extraction after meaningful edits, updating confidence and gaps, and measuring coverage, traceability, review effort, and downstream agent usefulness rather than judging the effort by volume of generated text alone.
