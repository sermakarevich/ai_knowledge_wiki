> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Dhaani: A Data-Flow-Driven Tool for Greenfield Construction and Brownfield Modernisation — Intermediate

## The problem

Large language models can generate plausible code quickly, yet an end-to-end prompt leaves a working engineer with little control
over the decisions that matter most for long-lived software: how the system is decomposed, what interfaces modules promise to
each other, and which domain assumptions must survive later revisions and re-execution.

That gap between exploration speed and verification burden is especially costly in scientific software, where assumptions span data
acquisition, cleaning, transformation, modelling, validation, and reporting, and a single silent change in array shapes, physical
units, shared state handling, or numerical semantics can invalidate downstream results while the code still looks convincing.

Repository modernisation sharpens the same risk across files rather than within a single pipeline, because translating each file plausibly
can still omit repository-level behaviour or break cross-file interfaces that only become visible once callers, shared stores, and
external interactions are viewed together, leaving maintainers to discover omissions at integration time.

Dhaani responds to this engineering problem between a natural-language goal and trustworthy modules by making decomposition, data
dependencies, and module contracts visible before any code is accepted, so review happens against an explicit structure rather than
against a finished but opaque code dump.

Unlike a one-shot prompt or an ephemeral chat plan, the same annotated diagram remains editable, is saved with the project, and is used
to order generation work, which turns structured-analysis data-flow thinking from passive documentation into an active boundary that
governs what gets built and in which order for scientists, engineers, and maintainers alike.

## Main ideas

1. **ADFD as a persistent development artifact:** the annotated data-flow diagram is treated as the primary development object rather
than a sketch or chat transcript, recording processes, data stores, external entities, labelled and typed flows, per-process specifications,
and editable pre-conditions and post-conditions in a saved graph that governs later work, where declared flows expose which processes
are eligible next while carrying already ratified upstream interfaces into bounded generation requests, and larger recovered graphs keep
strongly connected processes together while their component graph is topologically ordered into bounded groups.

2. **Greenfield Build with bounded ratification:** from a project name, free-form specification, optional dataset path, and a selected Python
or managed-framework target, Dhaani drafts an inspectable graph that the user can extend, prune, reconnect, rename, lay out automatically,
or review with specification assistance before any module code is accepted, while auto-generated details propose per-process responsibilities,
typed inputs and outputs, and pre-conditions and post-conditions that all remain editable, and selecting a single process opens a bounded work
item where the assistant proposes code plus explanation for the user to edit, execute, discuss, accept, or send back, with each round retained
as ratify, revise, refute, or reject so accepted modules preserve why they were accepted and failures stay localised.

3. **Brownfield Migrate with inference and round-trip repair:** for an existing local Fortran repository moving to Python, Dhaani first builds
a compact static profile and recovers a repository-level diagram of processes, shared stores, external interactions, and cross-file flows, offering
a less expensive single-pass inference mode or a more detailed two-pass inference mode with bounded iteration limits and coverage checks plus an
optional checkpoint to inspect or edit the graph before generation, after which target generation implements the named responsibilities and interfaces
from that source contract in bounded dependency groups, and a freshly inferred target diagram is compared with the source graph so missing or additional
processes, stores, and flows focus a bounded correction pass on structural gaps instead of restarting the migration.

4. **Results workspace separating diagnosis from behaviour:** live progress identifies the active stage while persistent history keeps completed runs
reopenable, and a dedicated results workspace provides overview, source-target graph comparison, semantic alignment, generated-code browsing, error
taxonomy, and execution-detail views in one place, so a maintainer can browse every generated file, inspect unmatched graph elements and categorised
diagnostics, and trace per-stage time, model calls, token use, and provider cost to locate whether an incomplete result originated in source inference,
target generation, or refinement, while dashboard scores are treated explicitly as operational diagnostics distinct from independent behavioural probes.

5. **Local-first deployment with model choice:** projects, generated code, diagrams, and interaction logs remain on the local machine, with each project
persisted as a standalone directory through a bundled interface and companion local service, while a provider adapter isolates model-specific APIs so the
user can select a cloud provider or a locally hosted model server, credentials are entered through a local settings panel and stored in a local application
configuration file separate from project directories, so cloud selection transmits the relevant specification or code context to that provider whereas a local
model avoids that transfer, the application itself is free to use with external model charges remaining the user's responsibility, and bundled sample projects
give immediate exploration without requiring a long live migration first.

## How it works

The greenfield path begins with intent expressed as ordinary requirements plus an optional dataset, from which Dhaani drafts the diagram before proposing
code, so the engineer reviews decomposition and contracts while changes are still cheap moves of boxes and arrows rather than rewrites of interdependent
modules, with assisted specification review, multiple diagrams per project, and a workflow view in data-dependency order making incomplete modules obvious.

Implementation then proceeds one eligible process at a time in dependency order, meaning independent modules can be completed first while downstream work
automatically receives the reviewed interfaces and code of its predecessors, which is where scientific assumptions about shapes, units, and interface choices
would otherwise propagate silently through a pipeline built in a single pass, and each process round preserves the model proposal, code and output views,
revision feedback, human decision, and final implementation together as a ratification record that shows why a module was accepted.

The brownfield path follows the same contract-first logic in reverse, starting from code rather than prose: static profiling plus source inference recovers the
repository contract, the engineer can pause at the checkpoint to correct processes, stores, or flows that inference missed or invented, and only then does
generation implement those named responsibilities in dependency-group order, after which the round-trip comparison infers the target diagram independently and
diffs it against the source diagram, converting vague unease about completeness into a concrete list of unmatched elements for bounded refinement with telemetry
preserved throughout to distinguish inference weakness from generation weakness.

## Evidence

On two published scientific synthesis tasks reconstructed from natural-language descriptions alone using the same model and matched interaction budget as the
comparison systems, Dhaani produced executable systems where the matched low-code and no-code baselines failed or were substantially less accurate, including
a peptide classifier reported at 97.6% accuracy compared against low-code and no-code baselines that were non-functional on that same classification task.

On astrophysical regression over a dataset of 76,455 galaxies compared against functional low-code baselines built with the same model and interaction budget,
Dhaani's errors were 5–12x lower than the errors of those functional low-code baselines, which frames the gain as accuracy improvement on a shared large-scale
regression workload rather than merely producing runnable code.

The same structured approach applied to a controlled challenge of 600 tasks spanning sequence, selection, and iteration categories compared against the prior state
of that benchmark is reported as the first success across all categories, meaning coverage extended to every category where earlier reported attempts had not jointly
succeeded on that same benchmark.

On a brownfield study of 50 open-source Fortran repositories above a thousand lines each without an existing public Python translation, evaluated with 382 fixed
source-oracle probes that execute the pinned Fortran routines directly or through a Fortran-to-Python bridge compared against two direct translation baselines on
those same 382 planned probes, Dhaani Migrate made every planned target runnable and passed 327 of the 382 probes at 85.6% compared against 83 probes passed
at 21.7% of the same planned-probe denominator for each of the two direct translation baselines.

Those baselines made only 99 runnable targets for the first baseline compared against every planned target runnable for Dhaani Migrate, and only 98 runnable targets
for the second baseline compared against every planned target runnable for Dhaani Migrate, so the headline gap reflects repository completeness on the shared probe
set rather than only per-routine skill.

Conditional on the targets each system did make runnable, the baselines agreed on 83.8% for the first baseline compared against 85.6% overall passage for Dhaani
on all planned probes, and on 84.7% for the second baseline compared against 85.6% overall passage for Dhaani on all planned probes, which the paper interprets
as evidence that the improvement comes primarily from making more of the repository work rather than from inflated per-routine accuracy.

Two no-diagram ablations passed only 11.0% for the stronger ablation compared against 85.6% for the full Dhaani workflow on the same probe denominator, and only 3.7%
for the weaker ablation compared against 85.6% for the full Dhaani workflow on the same probe denominator, supporting the diagram-plus-workflow mechanism rather
than attributing success to model choice alone, while breadth is reported as 40 of the 50 repositories passing all their probes compared against the much lower
runnable-target counts of 99 and 98 for the two direct baselines on that same 50-repository collection.

## How to apply it

Use the diagram as the review boundary on a new pipeline by writing the goal, datasets, and acceptance expectations first, drafting the process-and-flow graph,
and refusing to ratify code until typed inputs, outputs, stores, external entities, and pre-conditions and post-conditions read correctly to a colleague who never
saw the prompt, because every correction at that stage prevents a family of downstream interface mismatches that are expensive to unwind later.

Keep generation batches small and dependency-ordered by ratifying upstream modules before prompting for their consumers, carrying the accepted interfaces forward
explicitly, executing each proposal locally, and recording ratify, revise, refute, or reject with a short reason, so provenance shows which assumptions were checked
and a later failure can be localised to one module rather than re-litigating the whole system.

Migrate an older repository by starting from recovery rather than translation: select the inference depth deliberately, inspect the recovered graph at the checkpoint for
missing shared stores and cross-file flows, bound inference and refinement iterations to fit the available model budget, generate in dependency groups, and treat the
source-target diff as the work list for the correction pass instead of line-editing generated files ad hoc without repository context.

Separate operational signals from behavioural proof during assessment by using the overview, graph comparison, semantic alignment, generated-code, error taxonomy, and
execution-detail views to diagnose where a run is weak, while reserving independent source-oracle checks that execute the original routines for claims about preserved
behaviour, and by tracing time, model calls, tokens, and cost per stage so the next run can spend inference, generation, or refinement budget where the trace shows
the bottleneck, keeping projects as versioned directories with saved diagrams and ratification logs so future maintainers can distinguish a source-inference gap from
a target-generation gap without rerunning history.
