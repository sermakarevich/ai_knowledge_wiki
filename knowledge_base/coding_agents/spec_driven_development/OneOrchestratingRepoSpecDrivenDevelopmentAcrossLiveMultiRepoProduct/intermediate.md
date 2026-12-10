> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# MediumOne Orchestrating Repo: Spec-Driven Development Across a Live Multi-Repo Product | by Provectus | Provectus Articles | Medium — Intermediate

## The problem

The team had already made spec-driven development work inside individual
services, and that success exposed the next bottleneck. A meaningful
product change rarely stayed inside one repository. A user-facing tweak
could start as a frontend prop change, imply an application programming
interface contract change, require a database migration, and end with an
infrastructure environment variable change. Each link of that chain lived
in a different place: product intent in tickets, architectural decisions
in old chat threads, service contracts inside the service that owned them,
and setup steps scattered across per-service guides.

Neither engineers nor the coding assistant could therefore see the whole
picture at once. Engineers wanted to own features end to end rather than
slicing work by specialty and stalling at handoffs, but per-repository
specs re-fragmented exactly the cross-service context such ownership
needs. The assistant had the complementary weakness: it writes plausible
code quickly, yet without shared cross-service context it guesses at the
parts it cannot see, producing confident suggestions that break elsewhere.

Two familiar structural answers were considered and rejected. A true
monorepo was walked away from quickly because every service already had
its own continuous integration pipeline, deployment lifecycle, and release
cadence, so collapsing them meant rewriting delivery machinery while
still shipping to production users. Git submodules imposed a different
daily tax in recursive cloning, pinned-commit drift, and disappearing
branches that outweighed the fragmentation pain they were meant to solve.
What was missing was a layer above the services where shared intent,
architecture, and assistant behavior could live once while services kept
their independence.

## Main ideas

1. **Orchestrating repository as a shared layer above services.**
A separate Git repository holds product documentation, architecture notes,
the spec-driven framework, assistant configuration, setup scripts, and
cross-cutting infrastructure, while a git-ignored services directory is
populated at setup time from a small list of clone URLs. The developer
clones only this orchestrating repository and works with backend,
frontend, mobile, and shared context side by side in one integrated
development environment window. Each service keeps its own history,
pipeline, and deployment cadence, so the team gains whole-product
visibility without merging delivery machinery.

2. **Assistant configuration as a first-class team artifact.**
Central project instructions, specialized per-stack agent profiles,
reusable skills, model context protocol server connections, lightweight
hooks, and custom slash commands live once at the orchestrating
repository root instead of drifting across per-repository setups. Each
specialist encodes conventions and review checklists a single time, for
example the frontend lead for interface conventions or the backend lead
for service conventions, and every other engineer inherits them
automatically. The assistant therefore starts each conversation with
working knowledge of the codebase, and an engineer working outside their
specialty still operates under that specialty's standards.

3. **Spec-driven framework lifted from per-service to per-product.**
The open-source framework used here walks the assistant through Spec,
Tech, Tasks, Implement, and Verify, with every step landing in a plain
markdown file the next step consumes. Moving it from per-service
directories to one shared framework directory and one shared context
tree reflects the real dependency chain: interface, contract, migration,
and infrastructure changes belong to one feature and must be reasoned
about together. Run-once foundational commands capture Product, Roadmap,
and Architecture baselines, while the per-feature pipeline runs for every
meaningful change, and parallel pipelines are allowed except when stacked
on the same modules.

4. **Commit Fan-Out and whole-workspace refresh for multi-repo shipping.**
One commit slash command scans every repository for changes, creates
consistently named feature branches, generates per-repository commit
messages from the actual diffs, pushes branches and opens merge requests
through integrations, and updates the project ticket with a summary and
test cases. The merge requests are designed as one additive,
backward-compatible semantic change linked to the same spec so they merge
in any order, while non-compatible decisions are surfaced in the spec for
human sequencing. A companion refresh script pulls, installs, and
migrates across all repositories in one pass so each local checkout
tracks the latest branch instead of drifting.

## How it works

Setup begins with a single clone of the orchestrating repository. The
services directory arrives empty because it is git-ignored, and a setup
script clones every service repository, installs dependencies, and brings
the stack up locally. The canonical service list is a small array of
clone URLs inside that script, leaning on each engineer's existing Git
access rather than storing credentials, so adding a service is a minimal
reviewable change. After setup the whole product is visible in one window
and the assistant answers follow-up questions against the same shared
material the engineer sees.

Assistant behavior is configured through complementary layers. The root
instruction file loads at the start of every conversation and carries
shared product and architectural context. Per-stack agent profiles supply
specialized conventions for backend, frontend, mobile, infrastructure, and
security work. Short reusable skill files encode repeatable tasks such as
scaffolding a component or running a review checklist. Server connections
let the assistant reach local databases, browser automation, and the
hosting platform for merge requests. Hooks fire on file edits to
auto-lint, track type checks, or surface reminders when entities change,
and custom slash commands compress multi-step workflows behind short verbs.

Feature work follows a strict markdown pipeline. Spec states what the
feature does for the user in plain language with acceptance criteria.
Tech states how it will be built, with diagrams and trade-offs. Tasks
breaks the work into reviewable units sized for a single sitting.
Implement runs the tasks one at a time while adhering to the spec and
tech plan. Verify performs a final structured pass against the
acceptance criteria to confirm the feature is truly done. Because each
step produces a file the next step reads, nothing consequential lives
only in a chat thread, and reviewers inspect intent before implementation.

Shipping closes the loop without reintroducing manual repetition. When a
feature touches backend, frontend, mobile, and infrastructure at once,
the engineer invokes one command and reviews the proposed branches and
messages before anything is pushed. The assistant keeps the change
additive and backward-compatible wherever possible so the resulting merge
requests can land in any order without leaving the system half-migrated.
The engineer owns the judgment call on anything that cannot be made
compatible, and the refresh script restores a coherent workspace
afterward across every repository.

## Evidence

Onboarding fell from one or two weeks of scavenger-hunt setup, spread
across guides and tribal knowledge, to day-one productivity with the
whole product cloned, running locally, and open in one window. The
mechanism is concrete rather than cultural: one orchestrating clone plus
one setup script replaces a multi-guide hunt, and the assistant answers
follow-ups against the same shared context the newcomer just installed.
For a team receiving new engineers, the comparison is between weeks of
fragmented discovery before and a single first day with a running system
after.

Shipping a feature that touches four repositories at once fell from about
thirty minutes of repetitive branching, committing, and ticket updating
to under a minute of confirmation. The after-state is one commit command
producing four merge requests plus one ticket update, compared with four
separate cycles of branch, commit, push, open-request, and ticket
maintenance before. The reported saving is therefore roughly thirty-fold
on the mechanical portion of cross-repository delivery, with review
retained because the engineer still approves branches and messages before
anything is pushed.

Documenting the architecture of a live mid-life product moved from work
that was never prioritized, because it competed with shipping, to work
completed in an afternoon of reviewing and correcting generated baselines.
The comparison is between documentation as a separate chore that lost
every prioritization battle before and documentation as the workflow
after, where foundational commands capture the system as it stands and
the per-feature pipeline keeps it current. That outcome was demonstrated
brownfield on a system with production users, not on a greenfield
prototype where documentation is cheap.

The work model shifted from specialty-sliced tickets that stalled at
handoffs to single-engineer end-to-end ownership spanning spec, backend,
frontend, mobile, and infrastructure as one piece of work. The team
describes this as spine-and-arms engineering: a vertical spine of
architectural judgment with arms reaching across stacks, where the spec
defines what to build and the assistant supplies the conventions
specialists encoded once. Assistance itself became safer because the
assistant reasons against the same structured cross-service context the
engineer sees, reducing plausible-but-wrong suggestions compared with
guessing at unseen repositories, and refactoring gained a safety net
because re-running verification against documented acceptance criteria
flags intent-breaking changes compared with refactoring against intent
that lives nowhere.

## How to apply it

Start with spec-driven discipline on live work before adding any shared
layer. Run the per-feature pipeline of Spec, Tech, Tasks, Implement, and
Verify on real changes inside one repository at a time, so reviewable
intent, planned construction, and explicit verification become normal.
Add the orchestrating repository only when per-repository specs start to
limit cross-cutting work, the signal the pattern was designed for.

When that limit appears, create the shared layer incrementally without
rewriting delivery, with shared product context, architecture notes, framework files, assistant
configuration, and setup and refresh scripts, while leaving every
service's history, pipeline, and release cadence untouched. Run the
foundational Product, Roadmap, and Architecture commands against the
system as it currently stands and correct the generated baseline, then
run the per-feature pipeline on the next batch of real cross-service work,
keeping one rule: avoid stacking multiple in-flight features on one module.

Maintain the discipline that makes the machinery pay off. Nothing
consequential should live only in chat, invisible to the next step and reviewer.
Let the fan-out automate typing while the engineer owns judgment on scope,
compatibility, and merge order. Do not carry the overhead
when the fit is poor: a single service or a service plus one interface,
a team without a shared day-to-day assistant practice, a platform reorg
with unstable service boundaries, or strict per-repository access
controls that a clone-everything workspace would defeat.
