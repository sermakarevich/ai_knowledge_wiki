> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# # Spec-Driven Development Stops Too Early — Intermediate

Working engineers already know how to spec-drive a feature with modern tooling,
and the piece that comes out is usually coherent and well tested.
The difficulty described here starts after that early success,
when several features have landed and the project as a whole starts to wobble.
This page explains the problem in practical terms, the mechanism that causes it,
the remedy the article proposes, and how to put that remedy to work on a real codebase.

## The problem

Current spec-driven tooling, including GitHub Spec Kit and AWS Kiro along with BMAD and OpenSpec,
begins at feature scope and assumes the feature to be built has already been chosen.
A team therefore writes an explicit specification for the feature
while the surrounding project stays informal and held in conversation.
Inside the boundary of a feature, that arrangement works well,
because reviews and generated tasks keep the implementation close to stated intent.

Across a run of features, the missing project layer starts to matter.
Each feature specification quietly assumes an architecture,
and those assumptions drift apart because no authoritative document records
what the system is or how it is structured.
Build order gets chosen by feel, because no maintained plan maps dependencies
or says what should precede what.
Separate features solve the same problem in different ways,
because nobody wrote down the shared approach before feature work began.
Scope lives in the heads of the authors and shifts over time,
because what is in and out was never fixed in writing.

The article reports that this breakdown becomes visible around the fourth feature in a build sequence, compared with the first three features in that same sequence that still looked coherent enough to hide the drift. That timing matters for working engineers because it explains why early velocity feels misleading: the earliest specifications in the sequence, compared with later specifications that inherit the drift, succeed on their own terms while laying down incompatible foundations. By the time the inconsistency is obvious, repair means rework across already accepted work rather than a small correction to a plan.

Apparent escapes, viewed as hoped-for fixes compared with an actual project-level plan, do not fix the underlying gap. Very large context windows, described as million-token context windows compared with having no project-level anchor at all, still leave the agent without an authoritative statement of what the project is and in what order it should be built. Capacity to recall prior discussion is not the same as agreement about architecture, and recall alone does not resolve disagreements between per-feature assumptions. Constitution files and steering files are likewise insufficient, because they state guardrails rather than plans. They describe what should be avoided, compared with a plan that would define what the project is and how it is structured and what gets built in what order, so they constrain style without settling substance.

## Main ideas

1. **Project tier that makes project intent explicit.** The article proposes a project tier
that specifies the project before feature work begins,
producing Scope followed by Architecture followed by Implementation Plan.
Scope states what gets built and why, for whom it is built, and what is explicitly out of scope,
so later arguments about boundaries have a written reference.
Architecture defines components and data and technology choices and real risks,
so feature authors inherit shared structure instead of inventing parallel structures.
The Implementation Plan breaks the project into ordered features, maps dependencies among them,
and draws a minimum viable product line, so build order becomes a reviewed decision rather than a matter of feel.
This tier exists as the counterpart to feature-level practice,
moving project intent out of the author's head and into documents that can be checked and approved.

2. **Feature tier joined to the project tier at the implementation plan.** The lower tier carries out
Specify followed by Design followed by Tasks followed by Implement for every planned feature,
taking direction from the project tier rather than from ad hoc requests.
The implementation plan serves as the joining artifact between project thinking and feature execution:
project work produces it and feature work consumes it.
Planned features flow down through that seam into detailed specification,
while corrections discovered during feature design and implementation flow back upward so the plan stays truthful.
Because the seam is narrow and maintained, project reasoning and feature execution stay connected
without collapsing into an unwieldy unified process.

3. **Shared review and approval discipline with cascading invalidation.** Project and feature tiers follow a common quality discipline rather than separate rituals. A specialist drafts the artifact, the draft gets checked for consistency against upstream documents, an adversarial panel examines it, and a human approval gate authorizes it. The panel includes a critic and a pragmatist and a devil's advocate and a security reviewer, acting as several independent viewpoints compared with a lone drafter working without challenge. Review continues until no high-severity concerns remain open, versus proceeding while such concerns are still unresolved, so approval means sustained scrutiny rather than a quick glance. Approvals get sealed with a content hash, and editing an upstream artifact invalidates downstream artifacts until they are reviewed and re-approved, so change cascades downward from scope through architecture and plan into affected features in a controlled way.

## How it works

Work starts above the feature, with scope written before architecture and architecture written before planning.
Scope fixes the problem statement and the intended users and the boundary between included and excluded work,
which gives later design debates a point of return.
Architecture then commits to components and data shapes and technology choices,
and it names risks honestly instead of deferring them until code makes them unavoidable.
The Implementation Plan turns those commitments into an ordered set of features with dependencies mapped,
so a team can see what precedes what and where the minimum viable product boundary falls.

Feature execution begins only after that plan exists in approved form.
For a planned feature, Specify states the behavior and acceptance picture,
Design proposes how the behavior fits the agreed architecture,
Tasks breaks the design into implementable steps, and Implement carries those steps out.
At every transition, the new draft gets compared with the upstream plan and architecture and scope,
which catches drift while it is still cheap.
The adversarial panel then probes the draft from independent angles,
with the critic testing reasoning and the pragmatist testing operability
and the devil's advocate testing hidden assumptions and the security reviewer testing exposure.
The human gate that follows is substantive: approval authorizes downstream work,
and the sealing hash makes that authorization traceable.

Change has an explicit path rather than silent propagation.
When scope shifts, architecture and the plan and affected feature artifacts
lose their approved status until they are brought back into agreement and approved again.
When architecture is revised, the plan and dependent features follow the same route.
When feature work uncovers a planning mistake, the correction travels back through the seam
so the plan reflects what was learned instead of drifting from reality.
The result is that stale downstream work cannot quietly survive an upstream revision,
and the cost of change becomes visible instead of accumulating as hidden inconsistency.

## Evidence

The central observation is timing: coherence holds for a short run and then fails at around the fourth feature in a build sequence, compared with the first three features in that same sequence that still appeared sound. That pattern points to a systematic cause rather than uneven execution, because independent specifications naturally diverge when no shared anchor constrains them. The visible signs are the ones a working engineer recognizes from painful experience: per-feature architectural assumptions that disagree with each other, build order chosen by feel, duplicated solutions to the same problem arrived at through separate feature paths, and scope that shifted because it was never written down.

Context capacity does not explain away the pattern. The article treats million-token context windows as capacity compared with having no project-level anchor at all, and finds that capacity without an anchor still leaves the agent without authoritative guidance. Recall can surface prior text, but it cannot decide between conflicting per-feature assumptions or declare what should be built in what order. Guardrails show the same categorical limit: constitution and steering files state what should be avoided, compared with a project definition that would state what the system is and how it is structured and what gets built in what order. A team that only adds guardrails therefore gets more consistent style while architecture, sequencing, duplication, and scope remain unsettled.

The proposed remedy is supported by fit rather than by measurement. A project tier producing Scope and Architecture and Implementation Plan, understood as a fuller planning record compared with zero project-level artifacts in feature-only practice, gives every later consistency check something authoritative to check against. A joining seam at the implementation plan, understood as a maintained interface compared with many ad hoc handoffs between planning and building, explains how project intent can reach feature execution without being rewritten from scratch every time. A review panel with several independent viewpoints, compared with a lone drafter working without challenge, explains why defects get caught before approval rather than after release. Approval that requires no high-severity concerns left open, versus moving ahead while such concerns are still unresolved, explains what approval actually certifies. Hash-sealed cascading invalidation, understood as explicit re-approval compared with silent carryover of stale downstream work, explains why upstream edits cannot quietly leave the codebase inconsistent. Finally, the article bounds the claim with usage guidance: telescoping structure earns its keep where the feature set is not obvious and where six features into a project, compared with starting that same project with an explicit architecture, a team would otherwise reconstruct the architecture by studying accumulated code.

## How to apply it

Reserve the full approach for work where project shape is genuinely uncertain.
A greenfield effort of nontrivial size is the clearest case,
along with any project where, after a run of features,
the architecture would otherwise be discovered by reading code rather than by reading a plan.
For an isolated feature with obvious boundaries, compared with a multi-feature effort where sequencing is uncertain,
feature-level specification with ordinary review remains the proportionate choice,
because project-tier artifacts add ceremony without adding clarity.
The decision rule is practical: use telescoping rigor when the set of features and their order still need to be decided,
and stay lightweight when they do not.

When the full approach is warranted, start by writing scope narrowly enough to exclude as well as include.
Name the users and the problem and the reasons for building,
then state what is explicitly out so later pressure to expand has to confront a written line.
Draft architecture next, with components and data and technology choices and the risks that could force revision,
and invite challenge early while the cost of being wrong is still low.
Turn that architecture into an implementation plan that orders the features,
maps dependencies, draws the minimum viable product line, and becomes the document feature work consumes.

Enforce the discipline at project and feature tiers alike.
Require a drafted artifact, a consistency check against upstream documents,
adversarial review until no high-severity concerns remain open, and human approval sealed so later edits are detectable.
Treat the implementation plan as a maintained interface:
planned features flow down into Specify and Design and Tasks and Implement,
and corrections found during feature work flow back so the plan stays accurate.
When scope or architecture changes, re-approve the affected downstream artifacts
rather than letting them ride on stale approval.
The reference implementation organizes this as project-blueprint producing the plan document
and spec-driven-dev consuming it, available from the repository named in the summary metadata,
which teams can adopt directly or mirror with their own templates and gates.
