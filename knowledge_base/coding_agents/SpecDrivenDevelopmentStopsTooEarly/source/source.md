# # Spec-Driven Development Stops Too Early
Source: /private/tmp/sdd-sources/lee-george-telescoping-sdd.md
Kind: article
Fetched: 2026-12-09T12:45:44.895829+00:00
Tool: local-file

# Spec-Driven Development Stops Too Early
By Lee George, May 15, 2026. Source: https://medium.com/generative-ai/spec-driven-development-stops-too-early-d99d5229560a

Telescoping SDD: the same rigor, from the whole project down to the single feature.

Every serious AI coding tool ships a flavor of SDD — GitHub Spec Kit, AWS Kiro, BMAD, OpenSpec. Intent drift inside a feature is mostly solved. But every tool starts at the feature. They assume the feature already exists. SDD spec-drives the feature. The project is still vibes.

Symptoms around feature four: architecture never written down, each feature spec quietly assumed one and they disagree; build order was whatever felt right; two features solved the same problem two ways; scope lived in your head and changed.

Even million-token context windows do not fix it: without a project-tier anchor the agent loses the architectural plot.

Spec Kit constitution and Kiro steering files are guardrails, not plans. They tell what not to do, not what the project is, how it is structured, or what to build in what order.

Fix: Telescoping Spec-Driven Development. Project tier zooms out with Scope, Architecture, Implementation Plan:
- Scope: what we build and why, for whom, explicitly not in scope.
- Architecture: components, data, tech choices, real risks.
- Implementation Plan: project broken into ordered features, dependencies mapped, MVP line drawn.

Feature tier zooms in: for each planned feature, Specify, Design, Tasks, Implement.

Two tiers joined at exactly one artifact: the implementation plan. Project tier output, feature tier input. Seam runs both directions: features flow down, corrections flow down too.

Discipline shared across tiers: specialist drafts, consistency check against upstream docs, adversarial panel (critic, pragmatist, devil's advocate, security reviewer) until zero high-severity concerns, then human approval gate. Approvals sealed with content hash; edit invalidates downstream until re-approved. Changes cascade from scope down.

When to use: not for one feature (pure ceremony). Earns keep when features aren't obvious — greenfield nontrivial size, anything where six features in you'd discover architecture by archaeology.

Implementation: two skills — project-blueprint and spec-driven-dev — plan document is the file one produces and the other consumes. Source: github.com/leecgeorge/telescoping-sdd.

