> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Orchestrating Human-AI Software Delivery: A Retrospective Longitudinal Field Study of Three Software Modernization Programs — Intermediate

## The problem

Most evidence about AI in software engineering measures individual output: faster task completion
with a coding assistant, or success at resolving isolated repository issues on SWE-bench-style benchmarks.

What a working engineer actually owns is team delivery end to end: building technical understanding
of a legacy system, planning and decomposing the work, implementing across a real codebase,
verifying against requirements, reviewing through branches and pull requests, and coordinating release.

Individual speedups do not automatically reduce those coordination and integration costs,
and open-source field evidence suggests AI assistance can even raise integration time while raising output.

Long-horizon agent work makes this gap sharper, because decomposition quality, context management,
scaffolding, verification loops, and local error correction matter more as workflows get longer.

The paper therefore asks a delivery-level question rather than a tool-level one: what happens when agents
are embedded in an end-to-end workflow used by a hybrid human-AI team, maturing from tool-centric use toward orchestrated delivery.

## Main ideas

1. **Team-level orchestrated delivery as the unit of study.** The object of interest is not a model
completion or a single assisted task but a delivery program from technical understanding to validated first
release, coordinated by Chiron across repository ingestion, stack and business-logic analysis, documentation
synthesis, backlog generation, agent- and human-assigned execution, acceptance-criteria validation, and repository-native review.

2. **Orchestration maturity in four successive configurations.** Version 1 approximates tool-centric agent
use for analysis, documentation, backlog creation, and autonomous execution without unified lifecycle controls;
Version 2 adds CLI-orchestrated pipelines for context preparation, implementation, and validation; Version 3 adds
a shared workspace, task board, automatic task pickup, and first-generation validation against acceptance criteria;
and Version 4 adds repository authentication, branch and pull-request workflows, code review, document ingestion, process monitoring, and hybrid human-agent execution.

3. **Separation of observed outcomes from modeled effort.** Elapsed stage durations, backlog task counts,
issues reaching downstream validation, and first-release requirement coverage are treated as observed, while raw
person-days and senior-equivalent days are explicitly modeled from staffing scenarios rather than logged labor hours.

4. **Retrospective longitudinal benchmark with descriptive analysis.** Three modernization programs crossed
with a traditional baseline plus four platform versions give fifteen project-version cells that are serially dependent
successive configurations rather than independent replications, compiled retrospectively from engineering records and
practitioner recall and analyzed through trajectories, portfolio aggregates, and sensitivity checks rather than significance tests.

5. **A two-step improvement curve.** Early orchestration compresses understanding
and planning before downstream controls exist, so speed improves while validation
outcomes worsen; only the later acceptance-criteria-aware, repository-native,
review-aware workflow improves speed, coverage, and downstream issue load together,
which is the paper's central thesis that the largest gains come from embedding AI
in an orchestrated workflow rather than deploying an isolated coding assistant.

## How it works

Chiron begins by ingesting the target repository and reconstructing what the team
needs before it can safely change anything: technology stack, business logic,
existing documentation, and a generated backlog of executable tasks.

In the earliest configuration this pipeline is largely tool-centric, meaning
engineers invoke agents for local analysis, migration documentation, backlog
generation, and autonomous task execution, while validation and repository-native
review remain thin.

The middle configurations add coordination around that work: first CLI-orchestrated
pipelines that standardize context preparation, implementation, and validation, and
then a shared web workspace with a task board and automatic task pickup where each
task carries acceptance criteria that first-generation validation checks.

The mature configuration closes the loop in the repository itself: authenticated
access, branch and pull-request workflows, review before merge, additional document
ingestion, process monitoring, and hybrid execution in which humans and agents take
work according to judgment and capacity rather than agents running autonomously.

Measurement mirrors that pipeline with four consistently measured stages, namely
analysis, planning, implementation, and validation, while deployment is excluded
from the quantitative core because it was not represented consistently across
configurations.

Total duration is the sum over those four stages; downstream quality is normalized
as validation-stage issue load per one hundred tasks to handle the fact that
agentic backlogs are more granular than traditional ones; portfolio coverage is
task-weighted so the large accounting program does not count the same as the much
smaller mortgage program; and effort is modeled under an explicit six-person
traditional team versus five-person agentic team scenario with junior work weighted
at one-half senior equivalent under baseline assumptions.

## Evidence

Portfolio totals move from 36.0 summed project-weeks under the traditional baseline
to 9.3 summed project-weeks under mature Version 4, a 3.87-times speedup
corresponding to 74.2 percent less elapsed time, which is a duration comparison
rather than a literal concurrent-program makespan.

The same baseline-to-mature comparison reduces modeled raw effort from 1080.0
person-days under traditional staffing to 232.5 person-days under agentic staffing,
a 78.5 percent reduction, and modeled senior-equivalent effort from 1080.0
senior-equivalent days under traditional staffing to 139.5 senior-equivalent days
under agentic staffing, a reduction of 87.1 percent.

Downstream quality follows a two-step path rather than a straight line: validation-stage
issue load rises from 8.03 issues per 100 tasks under the traditional baseline to
8.63 issues per 100 tasks under Version 1 and then stands at 8.17 issues per 100
tasks under Version 2, before falling to 4.19 issues per 100 tasks under Version 3
and finally to 2.09 issues per 100 tasks under Version 4, a 74.0 percent reduction
from baseline to mature delivery.

Task-weighted first-release coverage moves in the opposite early direction and then
recovers: from 77.0 percent under the traditional baseline down to 52.6 percent
under Version 1 and 57.6 percent under Version 2, then up to 83.4 percent under
Version 3 and 90.5 percent under Version 4, a gain of 13.4 percentage points from
baseline to mature delivery.

The Version 1 to Version 4 contrast matters because both versions share the same
nominal five-person and three-senior-equivalent staffing scenario, unlike the
baseline-to-mature contrast which also changes team composition: delivery becomes
3.08 times faster, corresponding to 67.5 percent lower time and modeled effort,
issue load falls by 75.8 percent relative to Version 1 levels, and coverage rises
by 37.9 percentage points relative to Version 1 levels.

Project-level results point the same way by mature delivery: the banking program
moves from 8.75 issues per 100 tasks under its traditional baseline to 2.50 issues
per 100 tasks under Version 4 with coverage rising from 80 percent to 90 percent;
the accounting program moves from 8.00 issues per 100 tasks to 2.00 issues per 100
tasks with coverage rising from 75 percent to 90 percent; and the mortgage program
moves from 7.33 issues per 100 tasks to 2.18 issues per 100 tasks with coverage
rising from 90 percent to 95 percent.

Stage-level compression is largest and most consistent before code is written: the
banking program compresses analysis from 2.0 weeks under traditional delivery to
0.2 weeks under Version 4 and planning from 2.0 weeks to 0.2 weeks; the accounting
program compresses analysis from 5.0 weeks to 0.8 weeks and planning from 3.0 weeks
to 0.6 weeks; and the mortgage program compresses analysis from 1.5 weeks to 0.2
weeks and planning from 1.0 weeks to 0.2 weeks.

Part of the mature quality signal reflects where defects are caught rather than
only how many are created: approximately 51.4 percent of Version 4 issues
portfolio-wide are contained before validation through repository-native review,
with the banking program containing 20 of 40 pre-validation issues before 20 reach
validation, the accounting program containing 98 of 188 before 90 reach validation,
and the mortgage program containing 11 of 23 before 12 reach validation.

Modeled senior-equivalent savings remain large when the junior-to-senior weight is
varied: the reduction from traditional staffing to Version 4 staffing is 91.4
percent at a junior weight of 0.25 versus traditional levels, 87.1 percent at the
baseline weight of 0.50, 82.8 percent at a weight of 0.75, and still 78.5 percent
at a weight of 1.00 where juniors count as full seniors.

Leave-one-project-out checks keep the same qualitative signal: the Version 4 to
traditional duration ratio is 0.258 portfolio-wide versus 0.265 without the banking
program, 0.275 without the accounting program, and 0.243 without the mortgage
program, while the corresponding issue-load ratio is 0.260 portfolio-wide versus
0.255, 0.291, and 0.256 on the same subsets.

All of this is explicitly descriptive rather than causal, with no randomized
estimate, no attribution to any single model, prompt, tool, or workflow feature,
no cell-level provenance matrix separating durable records from practitioner
recall, single-organization scope, shifting task granularity, escape-only quality
measurement, scenario-dependent effort, no post-release reliability or lifecycle
cost data, and no independent external audit.

## How to apply it

Treat agent rollout as workflow design rather than tool procurement: do not judge
an assistant by faster local edits alone, but by whether analysis, planning,
implementation, validation, review, and release coordination improve together.

Sequence controls before scaling autonomy, because the early-configuration failure
mode in the study is instructive: compressing understanding and planning without
acceptance criteria and repository-native review produced faster stages alongside
higher validation issue load and lower first-release coverage than traditional
delivery.

Make acceptance criteria the contract between humans, agents, and reviewers: every
backlog item should state what done means in checkable form, validation should test
that contract rather than informally re-reading generated code, and hybrid
assignment should let agents draft and humans judge where risk is highest.

Move defect discovery earlier through repository-native practice: authenticated
branches, pull-request workflows, review before merge, and monitoring of work in
progress, so fewer issues escape to downstream validation where rework is more
expensive.

Measure like the study measures: separate observed elapsed time, validation
escapes, and release coverage from modeled staffing arithmetic; normalize escapes
per workload unit while remembering that tasks get smaller under agentic delivery;
weight portfolio coverage by workload rather than counting programs equally; and
stage quality into review versus validation versus post-release rather than
collapsing everything into one defect count.

Scope claims conservatively when reporting upward: present mature-versus-traditional
gains as associated system-level outcomes of architecture, workflow, review habits,
and operator learning changing together, keep the early-agentic to mature-agentic
comparison visible to distinguish orchestration from merely having agents, and track
post-release reliability, maintainability, convergence after first release, and
total lifecycle cost before calling the program a win.
