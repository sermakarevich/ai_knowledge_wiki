> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Spec-Driven Development Stops Too Early
**In one sentence:** Current spec-driven development tools spec-drive individual features while leaving the project itself unspecified, so telescoping SDD adds a project tier (Scope, Architecture, Implementation Plan) joined to the feature tier at the implementation plan with shared review and approval discipline.
## Key points
- Every serious AI coding tool (GitHub Spec Kit, AWS Kiro, BMAD, OpenSpec) starts at the feature level, assuming the feature already exists, so the feature is spec-driven while the project remains vibes.
- Intent drift inside a single feature is mostly solved, but without a project-tier anchor the agent loses the architectural plot even with million-token context windows.
- The failure surfaces around feature four as unwritten architecture with disagreeing per-feature assumptions, ad hoc build order, duplicated solutions to the same problem, and scope that lived in the author's head and changed.
- Constitution files (Spec Kit) and steering files (Kiro) are guardrails, not plans: they say what not to do, not what the project is, how it is structured, or what to build in what order.
- The fix is Telescoping SDD: a project tier (Scope, Architecture, Implementation Plan) zooming out and a feature tier (Specify, Design, Tasks, Implement) zooming in, joined at exactly one artifact — the implementation plan.
- Both tiers share one discipline: specialist drafts, consistency check against upstream docs, adversarial panel (critic, pragmatist, devil's advocate, security reviewer) until zero high-severity concerns, then a human approval gate sealed with a content hash.
- Changes cascade from scope down: any edit invalidates downstream artifacts until re-approved, while the seam runs both directions with features flowing down and corrections flowing down too.
- Telescoping SDD is not for a single feature (pure ceremony); it earns its keep for nontrivial greenfield work or any project where six features in you would otherwise discover the architecture by archaeology.
---
## The gap: SDD starts at the feature
**Covers:** Why feature-level SDD stops too early (tool landscape, feature-four symptoms, context-window and guardrail limits)

Current tools — GitHub Spec Kit, AWS Kiro, BMAD, OpenSpec — all ship a flavor of SDD, and intent drift inside a feature is mostly solved. But as the chunk puts it:

> "They assume the feature already exists. SDD spec-drives the feature. The project is still vibes."

Symptoms appear around feature four:

| Symptom | What happens |
|---|---|
| Unwritten architecture | Each feature spec quietly assumed an architecture, and the assumptions disagree |
| Ad hoc build order | Order was whatever felt right |
| Duplicated work | Two features solved the same problem two ways |
| Head-held scope | Scope lived in your head and changed |

Two commonly hoped-for fixes do not close the gap:

- Even million-token context windows do not fix it: without a project-tier anchor the agent loses the architectural plot.
- Spec Kit constitution and Kiro steering files are guardrails, not plans — they tell what not to do, not what the project is, how it is structured, or what to build in what order.

## The fix: telescoping SDD with two tiers
**Covers:** Project tier (Scope, Architecture, Implementation Plan) and feature tier (Specify, Design, Tasks, Implement), joined at the implementation plan

Telescoping SDD applies the same rigor from the whole project down to the single feature. Project tier zooms out with three artifacts:

- **Scope:** what we build and why, for whom, explicitly not in scope.
- **Architecture:** components, data, tech choices, real risks.
- **Implementation Plan:** project broken into ordered features, dependencies mapped, MVP line drawn.

Feature tier zooms in: for each planned feature, Specify, Design, Tasks, Implement.

The two tiers are joined at exactly one artifact: the implementation plan — the project tier's output and the feature tier's input. The seam runs both directions: features flow down, corrections flow down too.

## Shared discipline, when to use, and implementation
**Covers:** Cross-tier review and approval discipline, when telescoping SDD earns its keep, and the two-skill implementation

Discipline is shared across tiers:

1. Specialist drafts.
2. Consistency check against upstream docs.
3. Adversarial panel — critic, pragmatist, devil's advocate, security reviewer — until zero high-severity concerns.
4. Human approval gate.

Approvals are sealed with a content hash; an edit invalidates downstream artifacts until re-approved. Changes cascade from scope down.

When to use it: not for one feature (pure ceremony). It earns its keep when features aren't obvious — greenfield of nontrivial size, anything where six features in you'd discover architecture by archaeology.

Implementation: two skills — `project-blueprint` and `spec-driven-dev` — where the plan document is the file one produces and the other consumes. Source: `github.com/leecgeorge/telescoping-sdd`.
